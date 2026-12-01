from typing import Literal
from pydantic import BaseModel

class ReviewResult(BaseModel):
    sentiment: Literal["positive", "neutral", "negative"]
    summary: str
    
good = ReviewResult(sentiment="negative", summary="Food was cold.")
print(good)
print(good.sentiment)

bad = ReviewResult(sentiment="negative")