
from fastapi import FastAPI, HTTPException
from review_insights import classify_review, ReviewResult
from pydantic import BaseModel, ValidationError

app = FastAPI()

@app.get("/")
def home():
    return {"message": "HELLO OMG HELLO HELLO WELCOME"}



class ReviewIn(BaseModel):
    review_text: str
    
@app.post("/classify", response_model=ReviewResult)
def classify(review: ReviewIn):
    reply = classify_review(review.review_text)
    try:
        result = ReviewResult.model_validate_json(reply)
    except ValidationError:
        raise HTTPException(status_code=502, detail="Model returned an invalid answer")
    return result