from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_questions():
    response = client.get("/api/questions")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 10
    assert data[0]["text"] == "คุณคิดอย่างไรกับการทำงานเป็นทีม?"
