import csv
from typing import Literal
from pydantic import BaseModel, ValidationError
from dotenv import load_dotenv
import anthropic



class ReviewResult(BaseModel):
    sentiment: Literal["positive", "neutral", "negative"]
    summary: str
    severity: Literal["low", "medium", "high"]
    topic: Literal["late_delivery", "missing_or_wrong_item", "food_quality", "app_or_payment", "driver", "pricing", "praise", "other"]

load_dotenv()
client = anthropic.Anthropic()

SYSTEM_PROMPT = """You classify customer reviews for a food delivery app.
Reply with ONLY a JSON object with these fields:
- sentiment: "positive", "neutral" or "negative"
- topic: one of "late_delivery", "missing_or_wrong_item", "food_quality", "app_or_payment", "driver", "pricing", "praise", "other"
- severity: "low", "medium" or "high"
- summary: one sentence, 15 words or fewer
Do not include any other text."""

def classify_review(review_text):
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=200,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": review_text}],
    )
    
    for block in response.content:
        if block.type == "text":
            return block.text
    
with open("reviews.csv") as f:
    
    reader = csv.DictReader(f)
    for row in reader:
        reply = classify_review(row["review_text"])
        print(row["review_text"])
        print(reply)
    
        break
        
fake_reply = '{"sentiment": "negative", "topic": "cold_food", "severity": "high", "summary": "Order arrived an hour late."}'
try:
    result = ReviewResult.model_validate_json(fake_reply)
    print(result)
except ValidationError:
    print("Skipping this review")



