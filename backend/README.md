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

## 🧪 Testing

Run unit tests using Pytest:
```bash
PYTHONPATH=. pytest
```

## 📁 Project Structure

- `models/`: Pydantic schemas for questions and submissions.
- `services/`:
    - `matcher.py`: Pinecone integration and namespace-based search.
    - `reasoner.py`: Gemini AI integration.
- `scripts/`: Utility scripts (e.g., seeding).
- `data/`: Static JSON data (questions).
