import csv
from typing import Literal
from pydantic import BaseModel, ValidationError



class ReviewResult(BaseModel):
    sentiment: Literal["positive", "neutral", "negative"]
    summary: str
    severity: Literal["low", "medium", "high"]
    topic: Literal["late_delivery", "missing_or_wrong_item", "food_quality", "app_or_payment", "driver", "pricing", "praise", "other"]


with open("reviews.csv") as f:
    
    reader = csv.DictReader(f)
    for row in reader:
        print(type(row["rating"]))
    
        break
        
fake_reply = '{"sentiment": "negative", "topic": "cold_food", "severity": "high", "summary": "Order arrived an hour late."}'
try:
    result = ReviewResult.model_validate_json(fake_reply)
    print(result)
except ValidationError:
    print("Skipping this review")



