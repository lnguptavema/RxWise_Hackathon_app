import unittest

from backend.services.medicine_extraction import extract_medicine_names


class MedicineExtractionTests(unittest.TestCase):
    def test_extracts_known_medicines_from_ocr_text(self) -> None:
        text = "Dr. Sharma, 12 Main Road, Ph: 9999999999, Reg No: 12345. Crocin 650 BD Pantocid 40."
        self.assertEqual(extract_medicine_names(text), ["Crocin", "Pantocid"])

    def test_returns_empty_list_when_no_supported_medicine_is_found(self) -> None:
        text = "Dr. Sharma, 12 Main Road, Ph: 9999999999. Patient: John Doe, Timings: 8 AM."
        self.assertEqual(extract_medicine_names(text), [])


if __name__ == '__main__':
    unittest.main()
