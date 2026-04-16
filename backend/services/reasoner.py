import google.generativeai as genai
from config import settings

# Configure Gemini
genai.configure(api_key=settings.google_api_key)
model = genai.GenerativeModel(settings.google_ai_model)

class ReasonerService:
    @staticmethod
    def generate_reasoning(user_answers: list, matched_companies: list):
        """
        Generate reasoning for why the user matches certain companies.
        user_answers: list of dicts {question_no, text}
        matched_companies: list of company details and their aggregated scores
        """
        # Construct a prompt for Gemini
        prompt = (
            "You are an expert career counselor and culture fit specialist. "
            "Given the following job seeker's answers to 10 perspective questions and "
            "the top matching companies found by our system, please provide a "
            "concise and insightful explanation (in Thai) for each company match. "
            "Explain how their perspectives align.\n\n"
            f"User Answers: {user_answers}\n\n"
            f"Top Matches: {matched_companies}\n\n"
            "Format the output as a friendly and professional response in Thai."
        )
        
        response = model.generate_content(prompt)
        return response.text
