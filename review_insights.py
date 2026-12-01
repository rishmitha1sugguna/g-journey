import csv
from typing import Literal
from pydantic import BaseModel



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
        

