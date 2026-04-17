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
2. For each selected company, provide:
   - A star rating (1 to 5 stars) based on how well they match.
   - Deep, insightful reasoning in Thai.
   - A brief mention of the 'Semantic Match Strength' (the pinecone_score provided in candidates) in a natural way.

Output Structure:
{{
  "selected_matches": [
    {{
      "company_id": "string",
      "company_name": "string",
      "star_rating": number,
      "reasoning": "Deep analysis in Thai",
      "score_insight": "Briefly mention match strength based on technical score"
    }}
  ],
  "overall_analysis": "Summary of user's work style and values in Thai"
}}

Rating Guide:
- 5 stars: Exceptional alignment in almost every dimension.
- 4 stars: Strong alignment with minor differences in rhythm or style.
- 3 stars: Good alignment but some core values may differ.

Language: Always reason and analyze in Thai. Be professional, friendly, and encouraging.
"""

class ReasonerService:
    @staticmethod
    def select_and_analyze(user_answers: list, candidates: list, top_n: int):
        """
        Gemini selects the best companies from a pool of candidates and provides reasoning.
        """
        full_prompt = (
            f"{SYSTEM_PROMPT.format(top_n=top_n)}\n\n"
            f"--- DATA TO ANALYZE ---\n"
            f"User Answers: {json.dumps(user_answers, ensure_ascii=False)}\n\n"
            f"Candidate Companies: {json.dumps(candidates, ensure_ascii=False)}\n\n"
            f"--- END OF DATA ---\n"
            f"Please select the best {top_n} matches and output the JSON."
        )
        
        response = model.generate_content(full_prompt)
        
        try:
            # The SDK's response.text contains the raw string
            return json.loads(response.text)
        except json.JSONDecodeError:
            # Fallback if AI fails to return valid JSON
            return {"error": "AI failed to generate structured response", "raw": response.text}
