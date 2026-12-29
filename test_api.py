
from fastapi.testclient import TestClient
from api import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    
def test_bad_model_reply(monkeypatch)   :
    def fake_classify(text):
        return "this is not JSON"

    monkeypatch.setattr("api.classify_review", fake_classify)
    
    response = client.post("/classify", json = {"review_text": "food was cold"})
    assert response.status_code == 502
    

def test_stats():
    response = client.get("/stats")
    
    pythondict = response.json()
    
    assert response.status_code == 200
    assert "sentiment" in pythondict and "topic" in pythondict and "city" in pythondict
