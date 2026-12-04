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
        max_tokens=1000,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": review_text}],
    )
    

    for block in response.content:
        if block.type == "text":
            return block.text
       
   
        

def countBy(someInput, field):
    count = {}
    for r in someInput:
        if r[field] in count:
            count[r[field]] = count[r[field]] + 1
         
        else:
            count[r[field]] = 1
            
    return count
    


def city_count(someInput, filter, value):

    with open(someInput) as g:
        
        reader2 = csv.DictReader(g)
        
        counts = {}
        for row in reader2:
            if row[filter] == value:
                if row["city"] in counts:
                    counts[row["city"]] = counts[row["city"]] + 1
                
                else:
                    counts[row["city"]] = 1
        
        
        return counts
    

def main():
    with open("reviews.csv") as f:
    
        reader = csv.DictReader(f)
        results = []
        for row in reader:
            if not row["review_text"].strip():
                print(row["review_id"], "Empty Review, skipping")
                continue
                
                    
                    
            reply = classify_review(row["review_text"])
            
            try:
                result = ReviewResult.model_validate_json(reply)
                print(row["review_id"], result)
                row_data = result.model_dump()
                row_data["review_id"] = row["review_id"]
                row_data["city"] = row["city"]
                results.append(row_data)
                
                
            
            except ValidationError:
                print(row["review_id"], "Invalid AI reply, skipping", reply)
    
    columns = ["review_id", "sentiment", "topic", "severity", "summary", "city"]

    with open("results.csv", "w", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=columns)
        writer.writeheader()
        writer.writerows(results)

    print("Wrote results.csv")
    print(countBy(results, "topic"))
    print(countBy(results, "sentiment"))
    print(city_count("results.csv", "sentiment", "negative"))


if __name__ == "__main__":
    main()