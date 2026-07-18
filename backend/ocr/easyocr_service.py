import logging
from io import BytesIO
from typing import List, Optional

import numpy as np
from fastapi import UploadFile
from PIL import Image

logger = logging.getLogger(__name__)

try:
    import easyocr
except ImportError:  # pragma: no cover - optional dependency may be missing
    easyocr = None


class EasyOCRService:
    """Service wrapper around EasyOCR for prescription image text extraction."""

    def __init__(self, languages: Optional[List[str]] = None) -> None:
        self.languages = languages or ["en"]
        self._reader = None

    def _get_reader(self):
        if easyocr is None:
            raise RuntimeError("easyocr is not installed")
        if self._reader is None:
            logger.info("Initializing EasyOCR reader for languages: %s", self.languages)
            self._reader = easyocr.Reader(
                self.languages,
                gpu=False,
                verbose=False,
                model_storage_directory="/tmp/easyocr",
                )
        return self._reader

    async def extract_text(self, file: UploadFile) -> dict:
        """Extract OCR text and confidence values from an uploaded image."""
        if not file.content_type or not file.content_type.startswith("image/"):
            raise ValueError("Only image uploads are supported.")

        try:
            contents = await file.read()
            image = Image.open(BytesIO(contents)).convert("RGB")
            image_bytes = BytesIO()
            image.save(image_bytes, format="PNG")
            image_bytes = image_bytes.getvalue()

            reader = self._get_reader()
            results = reader.readtext(np.array(image), detail=1)

            text_blocks = []
            for item in results:
                box, text, confidence = item
                text_blocks.append({
                    "text": text,
                    "confidence": float(confidence),
                    "box": [[int(point[0]), int(point[1])] for point in box],
                })

            raw_text = "\n".join(block["text"] for block in text_blocks if block["text"].strip())
            confidence_values = [block["confidence"] for block in text_blocks]

            logger.info(
                "OCR completed for file=%s with %s text blocks",
                file.filename,
                len(text_blocks),
            )

            return {
                "raw_text": raw_text,
                "confidence_values": confidence_values,
                "text_blocks": text_blocks,
            }
        except RuntimeError as exc:
            logger.exception("EasyOCR initialization failed for file=%s", file.filename)
            raise RuntimeError("OCR service is unavailable. Please verify EasyOCR dependencies are installed.") from exc
        except Exception as exc:
            logger.exception("OCR processing failed for file=%s", file.filename)
            raise RuntimeError("OCR processing failed. Please try a clearer image.") from exc
