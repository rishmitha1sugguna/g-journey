
from review_insights import count_by, ReviewResult
import pytest
from pydantic import ValidationError


def test_count_by_counts_values():
    fake_results = [
        {"topic": "pricing"},
        {"topic": "driver"},
        {"topic": "pricing"},
    ]
    assert count_by(fake_results, "topic") == {"pricing": 2, "driver": 1}
    
def test_rejects_invalid_sentiment():
    bad_reply = '{"sentiment": "happy", "topic": "pricing", "severity": "low", "summary": "test"}'
    with pytest.raises(ValidationError):
        ReviewResult.model_validate_json(bad_reply)
        

def test_accepts_valid_sentiment():
    good_reply = '{"sentiment": "positive", "topic": "pricing", "severity": "low", "summary": "test"}'
    
    result = ReviewResult.model_validate_json(good_reply) 
    assert result.sentiment == "positive"
    
    
