from models.clause_detector import analyze_contract


def test_analyze_contract_detects_indemnification() -> None:
    text = "The customer will indemnify and hold harmless the vendor."
    result = analyze_contract(text)
    clause_types = {item["clause_type"] for item in result["findings"]}
    assert "indemnification" in clause_types
