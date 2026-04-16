import unittest
from unittest.mock import patch, MagicMock

# Mock settings before importing services that use them
mock_settings = MagicMock()
mock_settings.google_api_key = "dummy_key"
mock_settings.pinecone_api_key = "dummy_key"
mock_settings.pinecone_index_name = "dummy_index"

with patch('config.settings', mock_settings):
    from services.reasoner import ReasonerService

class TestReasonerService(unittest.TestCase):
    @patch('services.reasoner.model.generate_content')
    def test_generate_reasoning(self, mock_generate_content):
        # Mocking the Gemini response
        mock_response = MagicMock()
        mock_response.text = "นี่คือเหตุผลที่จำลองขึ้นมาสำหรับการแมตช์บริษัท"
        mock_generate_content.return_value = mock_response

        user_answers = [{"question_no": 1, "text": "I value teamwork"}]
        matched_companies = [{"company_name": "Tech Corp", "score": 0.85}]

        reasoning = ReasonerService.generate_reasoning(user_answers, matched_companies)

        # Assertions
        mock_generate_content.assert_called_once()
        self.assertIn("นี่คือเหตุผลที่จำลองขึ้นมา", reasoning)
        self.assertEqual(reasoning, "นี่คือเหตุผลที่จำลองขึ้นมาสำหรับการแมตช์บริษัท")

if __name__ == '__main__':
    unittest.main()
