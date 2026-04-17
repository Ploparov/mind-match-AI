# MindMatch AI (Backend)

This is the FastAPI backend for the MindMatch AI platform. It handles semantic search via Pinecone and reasoning via Gemini AI.

## 🛠️ Setup

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Environment Variables:**
   Create a `.env` file based on `.env.example`:
   ```env
   PINECONE_API_KEY=...
   PINECONE_INDEX_NAME=...
   GOOGLE_API_KEY=...
   GOOGLE_AI_MODEL=gemini-1.5-pro
   PINECONE_TOP_K=5
   LLM_TOP_N=3
   ```

3. **Seeding & Mocking Data:**
   To test the matching with custom companies and answers:
   - Open `scripts/seed_pinecone.py`.
   - Modify the `companies` list to add/remove organizations.
   - Update the `questions` list with "ideal answers" for each company.
   - Run the script to upsert data to Pinecone:
     ```bash
     python scripts/seed_pinecone.py
     ```

## 🔌 API Endpoints

- **`GET /health`**: System health check.
- **`GET /api/questions`**: Returns the 10 matching questions.
- **`POST /api/submit`**: Submit answers and get matches.

## 🧠 Technical Strategy

### Vector Search & Embedding
- **Model:** `multilingual-e5-large` (via Pinecone Inference).
- **Dimensions:** 1024.
- **Prefix Padding:** To optimize Thai language search for short answers, we use the prefix:  
  `Perspective on [Category]: [Answer]`
- **Context Isolation:** We use **10 separate Namespaces** in Pinecone (numbered "1" to "10").

### Scoring Logic
- **Metric:** Cosine Similarity.
- **Aggregation:** Total Score = Sum of similarity scores from all 10 questions.
- **Ranking:** 
    - Fetches `PINECONE_TOP_K` matches per question.
    - Returns the `LLM_TOP_N` companies with the highest aggregated scores for AI analysis.

## 🧪 Testing
```bash
PYTHONPATH=. pytest
```
