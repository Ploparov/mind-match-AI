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
- **`POST /api/submit`**: Submit answers and get AI-selected matches.

## 🧠 Technical Strategy

### Vector Search & Embedding
- **Model:** `multilingual-e5-large` (via Pinecone Inference).
- **Dimensions:** 1024.
- **Context Isolation:** We use **10 separate Namespaces** in Pinecone (numbered "1" to "10").

### AI-Driven Selection
Instead of a simple mathematical sort, the backend uses a two-stage approach:
1. **Candidate Retrieval:** Fetches the top-scoring companies from Pinecone across all 10 questions.
2. **AI Selection (Gemini 1.5 Pro):** Gemini analyzes the user's detailed answers against the candidates' culture data and selects the final Top N matches, providing deep, personalized reasoning and an overall profile analysis in structured JSON.

## 🧪 Testing
```bash
PYTHONPATH=. pytest
```
