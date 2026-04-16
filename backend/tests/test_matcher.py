import pytest
from unittest.mock import MagicMock, patch
import sys
import os

# Ensure the backend directory is in sys.path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

@pytest.fixture(autouse=True)
def mock_pinecone_settings():
    # Mock settings before importing services.matcher
    with patch('pydantic_settings.BaseSettings.__init__', return_value=None):
        with patch('config.settings') as mock_settings:
            mock_settings.pinecone_api_key = "test_key"
            mock_settings.pinecone_index_name = "test_index"
            mock_settings.google_api_key = "test_google_key"
            
            with patch('pinecone.Pinecone') as mock_pc:
                mock_pc_instance = MagicMock()
                mock_pc.return_value = mock_pc_instance
                mock_index = MagicMock()
                mock_pc_instance.Index.return_value = mock_index
                
                # Setup mock for Pinecone Inference
                mock_pc_instance.inference = MagicMock()
                
                yield {
                    'pinecone': mock_pc_instance,
                    'index': mock_index
                }

def test_get_matches(mock_pinecone_settings):
    # Import inside the test to ensure mocks are in place
    from services.matcher import MatcherService
    
    # Setup mocks
    mock_pc = mock_pinecone_settings['pinecone']
    mock_index = mock_pinecone_settings['index']
    
    # Mock embedding response
    mock_values = [0.1, 0.2, 0.3]
    mock_emb = MagicMock()
    mock_emb.values = mock_values
    mock_pc.inference.embed.return_value = [mock_emb]
    
    # Mock query response
    mock_query_response = {
        "matches": [
            {"id": "1", "score": 0.9, "metadata": {"company_id": "A"}}
        ]
    }
    mock_index.query.return_value = mock_query_response
    
    # Call service
    results = MatcherService.get_matches(1, "ตอบคำถาม", "Teamwork")
    
    # Assertions
    mock_pc.inference.embed.assert_called_once()
    mock_index.query.assert_called_once_with(
        vector=mock_values,
        top_k=5,
        namespace="1",
        include_metadata=True
    )
    assert results == mock_query_response
