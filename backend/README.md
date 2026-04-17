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
   ```

3. **Seeding Data:**
   To test the matching, seed your Pinecone index with mock company data:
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
- **Context Isolation:** We use **10 separate Namespaces** in Pinecone (numbered "1" to "10"). This ensures that a user's answer to "Teamwork" is only compared against companies' "Teamwork" values.

### Scoring Logic
- **Metric:** Cosine Similarity.
- **Aggregation:** Total Score = Sum of similarity scores from all 10 questions.
- **Ranking:** Returns the Top 3 companies with the highest aggregated scores.

## 🧪 Testing
```bash
PYTHONPATH=. pytest
```
