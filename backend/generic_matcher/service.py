import logging
import re
from difflib import SequenceMatcher

try:
    from backend.generic_matcher.database import SessionLocal, init_database
    from backend.generic_matcher.models import MedicineRecord
    from backend.generic_matcher.seed_data import seed_medicine_data
except ModuleNotFoundError:  # pragma: no cover - fallback for local runs
    from generic_matcher.database import SessionLocal, init_database
    from generic_matcher.models import MedicineRecord
    from generic_matcher.seed_data import seed_medicine_data

logger = logging.getLogger(__name__)


class MedicineMatcherService:
    """Match medicine names against a local SQLite medicine catalog."""

    def __init__(self) -> None:
        init_database()

    def _normalize(self, value: str) -> str:
        return re.sub(r'[^a-z0-9]+', ' ', value.lower()).strip()

    def _score_match(self, query: str, record: MedicineRecord) -> float:
        candidate_text = ' '.join([record.brand_name, record.generic_name, record.active_ingredient, record.therapeutic_class])
        query_norm = self._normalize(query)
        candidate_norm = self._normalize(candidate_text)
        if query_norm in candidate_norm:
            return 1.0
        return SequenceMatcher(None, query_norm, candidate_norm).ratio()

    def match_medicine(self, medicine_name: str) -> dict:
        if not medicine_name:
            return {
                'brand_name': '',
                'generic_name': '',
                'active_ingredient': '',
                'strength': '',
                'dosage_form': '',
                'estimated_brand_price': 0.0,
                'estimated_generic_price': 0.0,
                'estimated_savings': 0.0,
                'therapeutic_class': '',
                'explanation': 'No medicine name provided.',
            }

        with SessionLocal() as session:
            seed_medicine_data(session)
            query = medicine_name.strip()
            records = session.query(MedicineRecord).all()
            ranked = []
            for record in records:
                score = self._score_match(query, record)
                if score >= 0.35:
                    ranked.append((score, record))

            if not ranked:
                return {
                    'brand_name': medicine_name,
                    'generic_name': medicine_name,
                    'active_ingredient': medicine_name,
                    'strength': '',
                    'dosage_form': '',
                    'estimated_brand_price': 0.0,
                    'estimated_generic_price': 0.0,
                    'estimated_savings': 0.0,
                    'therapeutic_class': '',
                    'explanation': 'No local match found. Please consult a pharmacist for confirmation.',
                }

            ranked.sort(key=lambda item: item[0], reverse=True)
            record = ranked[0][1]
            savings = record.estimated_brand_price - record.estimated_generic_price
            return {
                'brand_name': record.brand_name,
                'generic_name': record.generic_name,
                'active_ingredient': record.active_ingredient,
                'strength': record.strength,
                'dosage_form': record.dosage_form,
                'estimated_brand_price': round(record.estimated_brand_price, 2),
                'estimated_generic_price': round(record.estimated_generic_price, 2),
                'estimated_savings': round(savings, 2),
                'therapeutic_class': record.therapeutic_class,
                'explanation': f'{record.brand_name} is commonly used for {record.therapeutic_class.lower()}. A generic option such as {record.generic_name} may offer lower cost while being therapeutically similar.',
            }
