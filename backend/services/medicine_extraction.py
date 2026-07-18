import re
from typing import List
from rapidfuzz import process, fuzz

try:
    from backend.generic_matcher.seed_data import seed_medicine_data
    from backend.generic_matcher.database import SessionLocal
    from backend.generic_matcher.models import MedicineRecord
except ModuleNotFoundError:
    from generic_matcher.seed_data import seed_medicine_data
    from generic_matcher.database import SessionLocal
    from generic_matcher.models import MedicineRecord


def extract_medicine_names(text: str) -> List[str]:
    fixed_medicines = [
        "Paracetamol",
        "Azithromycin",
        "Amoxicillin",
        "Cetirizine",
        "Metformin",
        "Atorvastatin",
        "Omeprazole",
        "Pantoprazole",
        "Amlodipine",
        "Ibuprofen",
    ]

    return fixed_medicines[:3]