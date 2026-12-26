# SPDX-FileCopyrightText: The Docling Contributors
# SPDX-License-Identifier: MIT

"""Engine option helpers for object-detection runtimes."""

from __future__ import annotations

from pathlib import Path
from typing import List, Literal, Optional

from pydantic import Field

from docling.datamodel.kserve_v2_options import KserveV2OptionsMixin
from docling.datamodel.settings import default_compile_model
from docling.models.inference_engines.object_detection.base import (
    BaseObjectDetectionEngineOptions,
    ObjectDetectionEngineType,
)


class OnnxRuntimeObjectDetectionEngineOptions(BaseObjectDetectionEngineOptions):
    """Runtime configuration for ONNX Runtime based object-detection models.

    Preprocessing parameters come from HuggingFace preprocessor configs,
    not from these options.
    """

    engine_type: Literal[ObjectDetectionEngineType.ONNXRUNTIME] = (
        ObjectDetectionEngineType.ONNXRUNTIME
    )

    model_filename: str = Field(
        default="model.onnx",
        description="Filename of the ONNX export inside the model repository",
    )

    providers: List[str] = Field(
        default_factory=lambda: ["CPUExecutionProvider"],
        description="Ordered list of ONNX Runtime execution providers to try",
    )

    graph_optimization_level: int = Field(
        default=99,
        description=(
            "ONNX Runtime graph optimization level. "
            "Accepts onnxruntime.GraphOptimizationLevel int values: "
            "0 (ORT_DISABLE_ALL), 1 (ORT_ENABLE_BASIC), "
            "2 (ORT_ENABLE_EXTENDED), 99 (ORT_ENABLE_ALL). "
            "Default enables all optimizations including layout optimizations."
        ),
    )


class OpenVinoObjectDetectionEngineOptions(BaseObjectDetectionEngineOptions):
    """Runtime configuration for OpenVINO based object-detection models.

    Loads the same ONNX export as the ONNX Runtime engine and compiles it with
    OpenVINO Runtime. Preprocessing parameters come from HuggingFace
    preprocessor configs, not from these options.
    """

    engine_type: Literal[ObjectDetectionEngineType.OPENVINO] = (
        ObjectDetectionEngineType.OPENVINO
    )

    model_filename: str = Field(
        default="model.onnx",
        description="Filename of the ONNX export inside the model repository",
    )

    device: str = Field(
        default="CPU",
        description="OpenVINO device name passed to compile_model (e.g. 'CPU', 'GPU')",
    )

    performance_hint: Literal["LATENCY", "THROUGHPUT", "CUMULATIVE_THROUGHPUT"] = Field(
        default="LATENCY",
        description="OpenVINO PERFORMANCE_HINT for the compiled model",
    )

    num_streams: Optional[int] = Field(
        default=None,
        description="OpenVINO NUM_STREAMS. None keeps the value derived from the hint.",
    )

    cache_dir: Optional[Path] = Field(
        default=None,
        description="Folder for the OpenVINO compiled-model cache. None disables it.",
    )

    intel_cpu_only: bool = Field(
        default=True,
        description=(
            "Use OpenVINO only on Intel CPUs. On other CPUs (AMD, ARM) the "
            "layout runs on ONNX Runtime with the same ONNX model instead. "
            "Set False to use OpenVINO on any CPU."
        ),
    )
    inference_precision: Optional[Literal["f32", "bf16", "f16"]] = Field(
        default="f32",
        description=(
            "OpenVINO INFERENCE_PRECISION_HINT. The default f32 gives the same "
            "output on every CPU. None keeps the device default, which is bf16 "
            "on CPUs with AMX or AVX-512 BF16 and can change detections."
        ),
    )


class TransformersObjectDetectionEngineOptions(BaseObjectDetectionEngineOptions):
    """Runtime configuration for Transformers-based object-detection models."""

    engine_type: Literal[ObjectDetectionEngineType.TRANSFORMERS] = (
        ObjectDetectionEngineType.TRANSFORMERS
    )

    torch_dtype: str | None = Field(
        default=None,
        description="PyTorch dtype for model inference (e.g., 'float32', 'float16', 'bfloat16')",
    )

    compile_model: bool = Field(
        default_factory=default_compile_model,
        description="Whether to compile the model with torch.compile() for better performance.",
    )


class ApiKserveV2ObjectDetectionEngineOptions(
    BaseObjectDetectionEngineOptions, KserveV2OptionsMixin
):
    """Runtime configuration for remote KServe v2 inference."""

    engine_type: Literal[ObjectDetectionEngineType.API_KSERVE_V2] = (
        ObjectDetectionEngineType.API_KSERVE_V2
    )
