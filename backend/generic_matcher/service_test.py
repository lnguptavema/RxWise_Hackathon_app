from backend.generic_matcher.service import MedicineMatcherService


def test_paracetamol_match_returns_rich_payload() -> None:
    result = MedicineMatcherService().match_medicine('Paracetamol')
    assert result['brand_name']
    assert result['generic_name']
    assert result['strength']
    assert result['dosage_form']
    assert result['estimated_savings'] >= 0
    assert 'therapeutic_class' in result
