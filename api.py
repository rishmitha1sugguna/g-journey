
from fastapi import FastAPI, HTTPException
from review_insights import classify_review, ReviewResult
from pydantic import BaseModel, ValidationError
import sqlite3

app = FastAPI()

@app.get("/")
def home():
    return {"message": "HELLO OMG HELLO HELLO WELCOME"}



class ReviewIn(BaseModel):
    review_text: str
    
    #this is a bit of redundant check that fastapi is doing here.
@app.post("/classify", response_model=ReviewResult)
def classify(review: ReviewIn):
    reply = classify_review(review.review_text)
    try:
        result = ReviewResult.model_validate_json(reply)
    except ValidationError:
        raise HTTPException(status_code=502, detail="Model returned an invalid answer")
    return result

@app.get("/stats")
def stats():
    con = sqlite3.connect("reviewspipeline.db")
    cur = con.cursor()
    
    sql1 = """
    SELECT sentiment, COUNT(*) FROM reviews WHERE sentiment IS NOT NULL GROUP BY sentiment ;
    """
    
    sql2 = """
    SELECT topic, COUNT(*) FROM reviews WHERE topic IS NOT NULL GROUP BY topic ;
    """
    
    sql3 = """
    SELECT city, COUNT(*) FROM reviews GROUP BY city;
    """
    
    cur.execute(sql1)
    sentimentcounts = cur.fetchall()
    
    cur.execute(sql2)
    topiccounts = cur.fetchall()
    
    cur.execute(sql3)
    citycounts = cur.fetchall()
    
    dict1 = dict(sentimentcounts)
    dict2 = dict(topiccounts)
    dict3 = dict(citycounts)
    
    con.close()
    
    return {
        "sentiment": dict1,
        "topic": dict2,
        "city": dict3
    }
        
        
    