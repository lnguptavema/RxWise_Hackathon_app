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
    if not text:
        return []

    with SessionLocal() as session:
        seed_medicine_data(session)
        records = session.query(MedicineRecord).all()

    medicine_names = [r.brand_name for r in records if r.brand_name]

    # Split OCR text into words
    words = re.findall(r"[A-Za-z0-9]+", text)

    detected = set()

    for word in words:
        match = process.extractOne(
            word,
            medicine_names,
            scorer=fuzz.ratio,
            score_cutoff=65
        )

        if match:
            detected.add(match[0])

    return list(detected)