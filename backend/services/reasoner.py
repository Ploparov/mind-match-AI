import json
import google.generativeai as genai
from config import settings

# Configure Gemini
genai.configure(api_key=settings.google_api_key)
model = genai.GenerativeModel(
    model_name=settings.google_ai_model,
    generation_config={"response_mime_type": "application/json"}
)

SYSTEM_PROMPT = """
You are the 'MindMatch AI' - an expert culture-fit specialist.
Your task is to analyze a job seeker's answers to 10 perspective questions and compare them with the 'Ideal Culture' values of several candidate companies.

Your Goal:
1. Select the top {top_n} companies that have the highest 'Perspective Alignment' with the user.
2. Provide a deep, insightful reasoning for why these companies match the user's mindset.
3. Output the result strictly in JSON format.

Output Structure:
{{
  "selected_matches": [
    {{
      "company_id": "string",
      "company_name": "string",
      "reasoning": "Deep analysis in Thai"
    }}
  ],
  "overall_analysis": "Summary of user's work style and values in Thai"
}}

Language: Always reason and analyze in Thai. Be professional, friendly, and encouraging.
"""

class ReasonerService:
    @staticmethod
    def select_and_analyze(user_answers: list, candidates: list, top_n: int):
        """
        Gemini selects the best companies from a pool of candidates and provides reasoning.
        """
        prompt = (
            f"User Answers: {json.dumps(user_answers, ensure_ascii=False)}\n\n"
            f"Candidate Companies (with their culture data): {json.dumps(candidates, ensure_ascii=False)}\n\n"
            f"Select the best {top_n} matches."
        )
        
        response = model.generate_content([
            {"role": "user", "parts": [SYSTEM_PROMPT.format(top_n=top_n), prompt]}
        ])
        
        try:
            return json.loads(response.text)
        except json.JSONDecodeError:
            # Fallback if AI fails to return valid JSON
            return {"error": "AI failed to generate structured response", "raw": response.text}
