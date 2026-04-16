import pytest
from unittest.mock import patch, MagicMock
import sys
import os

# Ensure the backend directory is in sys.path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

@pytest.fixture(autouse=True)
def mock_settings_and_services():
    with patch('pydantic_settings.BaseSettings.__init__', return_value=None):
        with patch('config.settings') as mock_settings:
            mock_settings.pinecone_api_key = "test_key"
            mock_settings.pinecone_index_name = "test_index"
            mock_settings.google_api_key = "test_google_key"
            
            with patch('pinecone.Pinecone') as mock_pc, \
                 patch('google.generativeai.configure') as mock_genai_config, \
                 patch('google.generativeai.GenerativeModel') as mock_genai_model:
                yield {
                    'settings': mock_settings,
                    'pc': mock_pc,
                    'genai_config': mock_genai_config,
                    'genai_model': mock_genai_model
                }

@pytest.fixture
def client(mock_settings_and_services):
    from fastapi.testclient import TestClient
    from main import app
    return TestClient(app)

@pytest.fixture
def mock_matcher():
    with patch('services.matcher.MatcherService.get_matches') as mock:
        yield mock

@pytest.fixture
def mock_reasoner():
    with patch('services.reasoner.ReasonerService.generate_reasoning') as mock:
        yield mock

def test_submit_answers(client, mock_matcher, mock_reasoner):
    # Mocking MatcherService response
    mock_match_1 = MagicMock()
    mock_match_1.score = 0.9
    mock_match_1.metadata = {"company_id": "comp-1", "company_name": "Company A"}
    
    mock_match_2 = MagicMock()
    mock_match_2.score = 0.8
    mock_match_2.metadata = {"company_id": "comp-2", "company_name": "Company B"}
    
    mock_results = MagicMock()
    mock_results.matches = [mock_match_1, mock_match_2]
    
    mock_matcher.return_value = mock_results
    
    # Mocking ReasonerService response
    mock_reasoner.return_value = "Mocked reasoning in Thai"
    
    # Payload
    payload = {
        "user_id": "user-123",
        "answers": [
            {"question_no": 1, "text": "I like teamwork"},
            {"question_no": 2, "text": "I like innovation"}
        ]
    }
    
    response = client.post("/api/submit", json=payload)
    
    # Assertions
    assert response.status_code == 200
    data = response.json()
    assert "top_matches" in data
    assert "reasoning" in data
    
    # Verify aggregation
    top_matches = data["top_matches"]
    assert len(top_matches) == 2
    
    # comp-1 should have 0.9 + 0.9 = 1.8
    # comp-2 should have 0.8 + 0.8 = 1.6
    comp_1 = next(m for m in top_matches if m["company_id"] == "comp-1")
    comp_2 = next(m for m in top_matches if m["company_id"] == "comp-2")
    
    assert comp_1["total_score"] == pytest.approx(1.8)
    assert comp_2["total_score"] == pytest.approx(1.6)
    
    assert data["reasoning"] == "Mocked reasoning in Thai"
    
    # Verify MatcherService was called for each answer
    assert mock_matcher.call_count == 2
    
    # Verify ReasonerService was called once
    mock_reasoner.assert_called_once()
