"""Inference helpers for the trained celebrity image classifier.

The training scripts are intentionally not imported here. Keeping the web app
on this small inference path avoids importing data-collection dependencies at
startup and makes the app easier to run in a clean environment.
"""

from __future__ import annotations

from io import BytesIO
from pathlib import Path
from typing import Any

import joblib
import numpy as np
from PIL import Image, UnidentifiedImageError
from skimage.feature import hog

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "first_model.joblib"
LABEL_ENCODER_PATH = BASE_DIR / "label_encoder.joblib"
CASCADE_PATH = BASE_DIR / "opencv" / "haarcascade_frontalface_default.xml"
IMAGE_SIZE = (128, 128)


class InvalidImageError(ValueError):
    """Raised when an uploaded file is not a readable image."""


def _load_models() -> tuple[Any, Any]:
    if not MODEL_PATH.exists() or not LABEL_ENCODER_PATH.exists():
        raise FileNotFoundError(
            "The trained model files are missing. Expected first_model.joblib "
            "and label_encoder.joblib next to app.py."
        )
    return joblib.load(MODEL_PATH), joblib.load(LABEL_ENCODER_PATH)


MODEL, LABEL_ENCODER = _load_models()


def _display_label(label: str) -> str:
    return str(label).replace("_", " ")


def _read_image(image_bytes: bytes) -> Image.Image:
    if not image_bytes:
        raise InvalidImageError("The uploaded file is empty.")
    try:
        image = Image.open(BytesIO(image_bytes))
        image.load()
    except (UnidentifiedImageError, OSError) as exc:
        raise InvalidImageError("The uploaded file is not a readable image.") from exc
    return image.convert("RGB")


def _largest_face(image: Image.Image) -> np.ndarray | None:
    """Return the largest Haar-detected face, or None when OpenCV is unavailable."""
    try:
        import cv2
    except ImportError:
        return None

    if not CASCADE_PATH.exists():
        return None

    rgb = np.asarray(image)
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    cascade = cv2.CascadeClassifier(str(CASCADE_PATH))
    if cascade.empty():
        return None

    faces = cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(48, 48),
    )
    if len(faces) == 0:
        return None

    x, y, width, height = max(faces, key=lambda face: int(face[2]) * int(face[3]))
    return rgb[y : y + height, x : x + width]


def _fallback_crop(image: Image.Image) -> np.ndarray:
    """Use a centered square when a detector is unavailable or misses a face."""
    rgb = np.asarray(image)
    height, width = rgb.shape[:2]
    side = min(height, width)
    left = (width - side) // 2
    top = (height - side) // 2
    return rgb[top : top + side, left : left + side]


def _extract_features(face: np.ndarray) -> np.ndarray:
    face_image = Image.fromarray(face.astype(np.uint8), mode="RGB").resize(
        IMAGE_SIZE,
        Image.Resampling.LANCZOS,
    )
    gray = np.asarray(face_image.convert("L"))
    features = hog(
        gray,
        pixels_per_cell=(8, 8),
        cells_per_block=(2, 2),
        orientations=9,
        feature_vector=True,
    )
    return features.reshape(1, -1)


def predict_image(image_bytes: bytes) -> dict[str, Any]:
    """Predict the celebrity in image bytes and return UI-ready JSON data."""
    image = _read_image(image_bytes)
    face = _largest_face(image)
    face_detected = face is not None
    if face is None:
        face = _fallback_crop(image)

    features = _extract_features(face)
    expected_features = getattr(MODEL, "n_features_in_", features.shape[1])
    if features.shape[1] != expected_features:
        raise RuntimeError(
            f"Feature mismatch: model expects {expected_features}, "
            f"but the image pipeline produced {features.shape[1]}."
        )

    encoded_prediction = MODEL.predict(features)
    raw_label = str(LABEL_ENCODER.inverse_transform(encoded_prediction)[0])

    probabilities = MODEL.predict_proba(features)[0]
    order = np.argsort(probabilities)[::-1][:3]
    predictions = [
        {
            "label": _display_label(LABEL_ENCODER.classes_[index]),
            "confidence": round(float(probabilities[index]), 4),
        }
        for index in order
    ]

    result: dict[str, Any] = {
        "label": _display_label(raw_label),
        "confidence": predictions[0]["confidence"],
        "predictions": predictions,
        "face_detected": face_detected,
    }
    if not face_detected:
        result["message"] = (
            "No face was detected, so the image was classified using its centered crop. "
            "For best results, upload a clear, front-facing portrait."
        )
    return result
