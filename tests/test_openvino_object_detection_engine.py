# SPDX-FileCopyrightText: The Docling Contributors
# SPDX-License-Identifier: MIT

from pathlib import Path

import pytest

from docling.datamodel.accelerator_options import AcceleratorOptions
from docling.datamodel.object_detection_engine_options import (
    OnnxRuntimeObjectDetectionEngineOptions,
    OpenVinoObjectDetectionEngineOptions,
)
from docling.datamodel.pipeline_options import LayoutObjectDetectionOptions
from docling.datamodel.stage_model_specs import OBJECT_DETECTION_LAYOUT_HERON
from docling.models.inference_engines.object_detection import factory
from docling.models.inference_engines.object_detection.base import (
    ObjectDetectionEngineInput,
    ObjectDetectionEngineType,
)
from docling.models.inference_engines.object_detection.factory import (
    create_object_detection_engine,
)
from docling.models.inference_engines.object_detection.onnxruntime_engine import (
    OnnxRuntimeObjectDetectionEngine,
)
from docling.models.inference_engines.object_detection.openvino_engine import (
    OpenVinoObjectDetectionEngine,
)


def test_openvino_engine_options_resolve_from_dict():
    layout_options = LayoutObjectDetectionOptions.model_validate(
        {
            "engine_options": {
                "engine_type": "openvino",
                "performance_hint": "THROUGHPUT",
                "num_streams": 2,
            }
        }
    )

    engine_options = layout_options.engine_options
    assert isinstance(engine_options, OpenVinoObjectDetectionEngineOptions)
    assert engine_options.performance_hint == "THROUGHPUT"
    assert engine_options.num_streams == 2


def test_openvino_heron_uses_onnx_export():
    config = OBJECT_DETECTION_LAYOUT_HERON.model_spec.get_engine_config(
        ObjectDetectionEngineType.OPENVINO
    )
    assert config.repo_id == "docling-project/docling-layout-heron-onnx"
    assert config.extra_config["model_filename"] == "model.onnx"


def test_openvino_matches_onnxruntime_on_heron():
    pytest.importorskip("openvino")
    pytest.importorskip("onnxruntime")
    import pypdfium2

    pdf = pypdfium2.PdfDocument(Path("tests/data/pdf/sources/2206.01062.pdf"))
    image = pdf[0].render(scale=1.0).to_pil()
    batch = [ObjectDetectionEngineInput(image=image)]
    accelerator_options = AcceleratorOptions(device="cpu", num_threads=2)

    outputs = {}
    for options in (
        OnnxRuntimeObjectDetectionEngineOptions(),
        # Compare OpenVINO numerics on any CPU, not only on Intel.
        OpenVinoObjectDetectionEngineOptions(intel_cpu_only=False),
    ):
        engine = create_object_detection_engine(
            options=options,
            model_spec=OBJECT_DETECTION_LAYOUT_HERON.model_spec,
            accelerator_options=accelerator_options,
        )
        engine.initialize()
        outputs[options.engine_type] = engine.predict_batch(batch)[0]

    reference = outputs[ObjectDetectionEngineType.ONNXRUNTIME]
    candidate = outputs[ObjectDetectionEngineType.OPENVINO]
    assert reference.label_ids

    # Detections with equal scores can come out in either order, so compare
    # them sorted by label and box position.
    def detections(output):
        return sorted(
            zip(output.label_ids, output.scores, output.bboxes),
            key=lambda det: (det[0], round(det[2][0]), round(det[2][1])),
        )

    got_dets, expected_dets = detections(candidate), detections(reference)
    assert [d[0] for d in got_dets] == [d[0] for d in expected_dets]
    for (_, got_score, got_box), (_, exp_score, exp_box) in zip(
        got_dets, expected_dets
    ):
        assert got_score == pytest.approx(exp_score, abs=1e-3)
        assert got_box == pytest.approx(exp_box, abs=1.0)


@pytest.mark.parametrize(
    ("vendor", "options", "expected"),
    [
        (
            "intel",
            OpenVinoObjectDetectionEngineOptions(),
            OpenVinoObjectDetectionEngine,
        ),
        (
            "amd",
            OpenVinoObjectDetectionEngineOptions(),
            OnnxRuntimeObjectDetectionEngine,
        ),
        (
            "other",
            OpenVinoObjectDetectionEngineOptions(),
            OnnxRuntimeObjectDetectionEngine,
        ),
        (
            "amd",
            OpenVinoObjectDetectionEngineOptions(intel_cpu_only=False),
            OpenVinoObjectDetectionEngine,
        ),
        (
            "amd",
            OpenVinoObjectDetectionEngineOptions(device="GPU"),
            OpenVinoObjectDetectionEngine,
        ),
    ],
)
def test_openvino_engine_runs_only_on_intel_cpus(
    monkeypatch, vendor, options, expected
):
    """On a CPU that is not Intel, the OpenVINO request falls back to ONNX Runtime."""
    monkeypatch.setattr(factory, "cpu_vendor", lambda: vendor)
    options = options.model_copy(update={"score_threshold": 0.42})

    engine = create_object_detection_engine(
        options=options,
        model_spec=OBJECT_DETECTION_LAYOUT_HERON.model_spec,
        accelerator_options=AcceleratorOptions(device="cpu"),
    )

    assert type(engine) is expected
    assert engine.options.score_threshold == 0.42
    assert engine.options.model_filename == options.model_filename
