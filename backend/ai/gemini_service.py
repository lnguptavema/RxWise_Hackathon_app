import json
import logging
import os
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, Optional

from pydantic import ValidationError

try:
    from backend.ai.schemas import PrescriptionExtraction
except ModuleNotFoundError:  # pragma: no cover - fallback for local runs
    from ai.schemas import PrescriptionExtraction

logger = logging.getLogger(__name__)


class GeminiService:
    """Service for extracting structured prescription details using Google Gemini Flash."""

    def __init__(self, api_key: Optional[str] = None, base_url: Optional[str] = None) -> None:
        self.api_key = api_key or self._load_api_key()
        self.base_url = base_url or "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

    def _load_api_key(self) -> str:
        env_path = Path(__file__).resolve().parents[1] / ".env"
        if env_path.exists():
            for line in env_path.read_text(encoding="utf-8").splitlines():
                if line.startswith("GEMINI_API_KEY="):
                    return line.split("=", 1)[1].strip().strip('"').strip("'")
        return os.getenv("GEMINI_API_KEY", "")

    def _build_prompt(self, raw_text: str) -> str:
        return f"""
You are a medical information extraction assistant.
Extract the prescription details from the following OCR text and return ONLY valid JSON.

Rules:
- Return a JSON object with keys: medicine_name, dosage, frequency, duration, notes
- Use empty string for values you cannot detect.
- If frequency or duration are not present, keep them as empty strings.
- Keep the response concise and medically neutral.
- Do not add markdown or extra explanation.

OCR text:
{raw_text}
"""

    def _parse_response(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        try:
            text = payload["candidates"][0]["content"]["parts"][0]["text"]
            cleaned = text.strip()
            if cleaned.startswith("```"):
                cleaned = cleaned.strip("`").strip()
                if cleaned.startswith("json"):
                    cleaned = cleaned[4:].strip()
            parsed = json.loads(cleaned)
            model = PrescriptionExtraction(**parsed)
            return model.model_dump()
        except (KeyError, IndexError, json.JSONDecodeError, ValidationError) as exc:
            logger.warning("Gemini response could not be parsed: %s", exc)
            return {
                "medicine_name": "",
                "dosage": "",
                "frequency": "",
                "duration": "",
                "notes": "",
            }

    def _request(self, prompt: str, retries: int = 3, timeout: int = 20) -> Dict[str, Any]:
        if not self.api_key:
            logger.warning("GEMINI_API_KEY is not configured; returning empty structured output")
            return {
                "medicine_name": "",
                "dosage": "",
                "frequency": "",
                "duration": "",
                "notes": "",
            }

        url = f"{self.base_url}?key={self.api_key}"
        payload = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseMimeType": "application/json"},
        }

        for attempt in range(retries):
            try:
                logger.info("Sending Gemini extraction request (attempt %s/%s)", attempt + 1, retries)
                request_data = json.dumps(payload).encode("utf-8")
                req = urllib.request.Request(
                    url,
                    data=request_data,
                    headers={"Content-Type": "application/json"},
                    method="POST",
                )
                with urllib.request.urlopen(req, timeout=timeout) as response:
                    raw_body = response.read().decode("utf-8")
                    return self._parse_response(json.loads(raw_body))
            except (urllib.error.URLError, urllib.error.HTTPError, json.JSONDecodeError, TimeoutError) as exc:
                logger.warning("Gemini request failed on attempt %s/%s: %s", attempt + 1, retries, exc)
                if attempt == retries - 1:
                    return {
                        "medicine_name": "",
                        "dosage": "",
                        "frequency": "",
                        "duration": "",
                        "notes": "",
                    }

    def extract_prescription_details(self, raw_text: str) -> Dict[str, Any]:
        """Extract structured prescription details from OCR text."""
        prompt = self._build_prompt(raw_text)
        return self._request(prompt)
