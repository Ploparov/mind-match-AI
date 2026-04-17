# MindMatch AI (Backend)

This is the FastAPI backend for the MindMatch AI platform. It handles semantic search via Pinecone and delegates final selection and reasoning to Gemini AI.

## 🛠️ Setup

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Environment Variables:**
   Create a `.env` file based on `.env.example`:
   ```env
   PINECONE_API_KEY=your_pinecone_key
   PINECONE_INDEX_NAME=mindmatch-index
   GOOGLE_API_KEY=your_gemini_key
   GOOGLE_AI_MODEL=gemini-3-flash-preview
   PINECONE_TOP_K=5
   LLM_TOP_N=3
   ```

3. **Seeding & Mocking Data:**
   To test the matching with custom companies and answers:
   - **Questions & Bubbles:** Open `data/questions.json` to modify the 10 survey questions and their suggested choice bubbles.
   - **Company Data:** Open `scripts/seed_pinecone.py`.
   - Modify the `companies` list to add/remove organizations.
   - Update the `questions` list with "ideal answers" for each company.
   - Run the script to upsert data to Pinecone:
     ```bash
     python scripts/seed_pinecone.py
     ```

## 🔌 API Endpoints

- **`GET /health`**: System health check.
- **`GET /api/questions`**: Returns the 10 matching questions.
- **`POST /api/submit`**: Submit answers and get AI-selected matches.

## 🧠 Technical Strategy

### Vector Search & Embedding
- **Model:** `multilingual-e5-large` (via Pinecone Inference).
- **Dimensions:** 1024.
- **Context Isolation:** We use **10 separate Namespaces** in Pinecone (numbered "1" to "10").

### AI-Driven Selection & Rating
The backend uses a two-stage approach:
1. **Candidate Retrieval:** Fetches the top-scoring companies from Pinecone across all 10 questions.
2. **AI Analysis (Gemini 3 Flash Preview):** 
    - **Selection:** Gemini selects the final matches from the candidates based on culture fit.
    - **Rating:** Instead of raw scores, Gemini assigns a **1 to 5 Star Rating** to each company.
    - **Structured Output:** Results are returned in JSON format including deep reasoning and an overall profile analysis.
    - **System Prompt:** The instruction logic and JSON structure for the AI are defined in `backend/services/reasoner.py` (see `SYSTEM_PROMPT`).

## 🧪 Testing
```bash
PYTHONPATH=. pytest
```
