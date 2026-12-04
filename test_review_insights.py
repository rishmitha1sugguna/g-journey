
from review_insights import countBy, ReviewResult
import pytest
from pydantic import ValidationError


def test_countBy_counts_values():
    fake_results = [
        {"topic": "pricing"},
        {"topic": "driver"},
        {"topic": "pricing"},
    ]
    assert countBy(fake_results, "topic") == {"pricing": 2, "driver": 1}
    
def test_rejects_invalid_sentiment():
    bad_reply = '{"sentiment": "happy", "topic": "pricing", "severity": "low", "summary": "test"}'
    with pytest.raises(ValidationError):
        ReviewResult.model_validate_json(bad_reply)
    
