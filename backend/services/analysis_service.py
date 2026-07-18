import logging
from typing import List, Optional

from fastapi import UploadFile

try:
    from backend.ai.gemini_service import GeminiService
    from backend.generic_matcher.service import MedicineMatcherService
    from backend.ocr.easyocr_service import EasyOCRService
    from backend.savings.calculator import SavingsCalculator
    from backend.services.medicine_extraction import extract_medicine_names
except ModuleNotFoundError:  # pragma: no cover - fallback for local runs
    from ai.gemini_service import GeminiService
    from generic_matcher.service import MedicineMatcherService
    from ocr.easyocr_service import EasyOCRService
    from savings.calculator import SavingsCalculator
    from services.medicine_extraction import extract_medicine_names

logger = logging.getLogger(__name__)


class AnalysisService:
    """Service that orchestrates prescription analysis steps."""

    def __init__(
        self,
        ocr_service: Optional[EasyOCRService] = None,
        gemini_service: Optional[GeminiService] = None,
        medicine_matcher: Optional[MedicineMatcherService] = None,
        savings_calculator: Optional[SavingsCalculator] = None,
    ) -> None:
        self.ocr_service = ocr_service or EasyOCRService()
        self.gemini_service = gemini_service or GeminiService()
        self.medicine_matcher = medicine_matcher or MedicineMatcherService()
        self.savings_calculator = savings_calculator or SavingsCalculator()

    async def analyze_prescription(self, file: UploadFile) -> dict:
        """Process an uploaded prescription image and return a structured analysis result."""
        content_type = file.content_type or ''
        if not content_type.startswith('image/'):
            raise ValueError('Only image uploads are supported.')

        logger.info('Starting OCR analysis for file=%s', file.filename)
        try:
            ocr_result = await self.ocr_service.extract_text(file)
        except Exception as exc:
            logger.exception('OCR failed for file=%s', file.filename)
            ocr_result = {'raw_text': '', 'confidence_values': [], 'text_blocks': []}
            fallback_message = str(exc)
        else:
            fallback_message = None

        raw_text = ocr_result.get('raw_text', '').strip() or 'No readable text detected'
        logger.info('Starting Gemini extraction for file=%s', file.filename)
        try:
            extraction = self.gemini_service.extract_prescription_details(raw_text)
        except Exception as exc:
            logger.exception('Gemini extraction failed for file=%s', file.filename)
            extraction = {'medicine_name': '', 'dosage': '', 'frequency': '', 'duration': '', 'notes': ''}

        normalized_name = extraction.get('medicine_name', raw_text)
        detected_medicines = extract_medicine_names(raw_text)

        if not detected_medicines:
            return {
                'filename': file.filename,
                'raw_text': raw_text,
                'confidence_values': ocr_result.get('confidence_values', []),
                'text_blocks': ocr_result.get('text_blocks', []),
                'normalized_name': normalized_name,
                'gemini_extraction': extraction,
                'medicines': [],
                'savings': {'estimated_brand_price': 0.0, 'estimated_generic_price': 0.0, 'estimated_savings': 0.0},
                'message': 'No supported medicines detected.' if not fallback_message else f'Analysis completed with fallback: {fallback_message}',
                'disclaimer': 'Always consult a doctor or pharmacist before changing medication.',
            }

        match_results = [self.medicine_matcher.match_medicine(name) for name in detected_medicines]
        medicines: List[dict] = []
        for match_result in match_results:
            try:
                savings = self.savings_calculator.calculate(
                    float(match_result.get('estimated_brand_price', 0.0)),
                    float(match_result.get('estimated_generic_price', 0.0)),
                )
            except Exception:
                savings = {
                    'estimated_brand_price': float(match_result.get('estimated_brand_price', 0.0)),
                    'estimated_generic_price': float(match_result.get('estimated_generic_price', 0.0)),
                    'estimated_savings': max(0.0, float(match_result.get('estimated_brand_price', 0.0)) - float(match_result.get('estimated_generic_price', 0.0))),
                }
            medicines.append({
                'brand_name': match_result.get('brand_name', ''),
                'generic_name': match_result.get('generic_name', ''),
                'active_ingredient': match_result.get('active_ingredient', ''),
                'strength': match_result.get('strength', ''),
                'dosage_form': match_result.get('dosage_form', ''),
                'estimated_brand_price': f"₹{savings.get('estimated_brand_price', 0.0):.0f}",
                'estimated_generic_price': f"₹{savings.get('estimated_generic_price', 0.0):.0f}",
                'estimated_savings': f"₹{savings.get('estimated_savings', 0.0):.0f}",
                'therapeutic_class': match_result.get('therapeutic_class', ''),
                'explanation': match_result.get('explanation', ''),
            })

        return {
            'filename': file.filename,
            'raw_text': raw_text,
            'confidence_values': ocr_result.get('confidence_values', []),
            'text_blocks': ocr_result.get('text_blocks', []),
            'normalized_name': normalized_name,
            'gemini_extraction': extraction,
            'medicines': medicines,
            'savings': {
                'estimated_brand_price': sum(float(item['estimated_brand_price'].replace('₹', '')) for item in medicines) if medicines else 0.0,
                'estimated_generic_price': sum(float(item['estimated_generic_price'].replace('₹', '')) for item in medicines) if medicines else 0.0,
                'estimated_savings': sum(float(item['estimated_savings'].replace('₹', '')) for item in medicines) if medicines else 0.0,
            },
            'message': None if not fallback_message else f'Analysis completed with fallback: {fallback_message}',
            'disclaimer': 'Always consult a doctor or pharmacist before changing medication.',
        }


analysis_service = AnalysisService()


async def analyze_prescription(file: UploadFile) -> dict:
    return await analysis_service.analyze_prescription(file)
