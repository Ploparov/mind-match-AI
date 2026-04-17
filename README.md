# MindMatch AI 🧬

MindMatch AI is an AI-powered platform designed to match job seekers with organizations based on **"Perspective Alignment"** (Culture Fit and Vision). Instead of traditional resume-based matching, the system uses a 10-question open-ended survey to measure alignment between a user's values and a company's ideal culture.

---

## 🚀 Getting Started

This project consists of two main parts: a **FastAPI Backend** and a **Next.js Frontend**.

### Prerequisites
- Python 3.9 or higher
- Node.js 18 or higher
- [Pinecone](https://www.pinecone.io/) Account (for Vector Database)
- [Google Gemini API Key](https://aistudio.google.com/) (for Reasoning AI)

### 🛠️ Installation & Setup

#### 1. Clone the Repository
```bash
git clone https://github.com/your-repo/MindMatchAI.git
cd MindMatchAI
```

#### 2. Backend Setup
```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
pip install -r requirements.txt
```
- Copy `.env.example` to `.env` and fill in your API keys.
- (Optional) Seed the database with mock data:
  ```bash
  python scripts/seed_pinecone.py
  ```

#### 3. Frontend Setup
```bash
cd ../web
npm install
```

---

## 🏃 Running the Application

### Start the Backend
```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload
```
The API will be available at `http://localhost:8000`.

### Start the Frontend
```bash
cd web
npm run dev
```
Open `http://localhost:3000` in your browser.

---

## 🧩 System Architecture

### High-Level Overview
```mermaid
graph TD
    User((User))
    Web[Next.js Frontend]
    API[FastAPI Backend]
    Pinecone[(Pinecone Vector DB)]
    Gemini[Gemini 1.5 Pro AI]

    User <-->|Interactive UI| Web
    Web <-->|JSON API / CORS| API
    API <-->|Vector Search / Namespaces| Pinecone
    API <-->|Reasoning / Analysis| Gemini
```

### Matching Sequence
```mermaid
sequenceDiagram
    participant User
    participant Frontend
    participant Backend
    participant Pinecone
    participant Gemini

    User->>Frontend: Answers 10 Questions
    Frontend->>Backend: POST /api/submit (answers)
    loop 10 Times (Per Question)
        Backend->>Pinecone: Query Namespace (N)
        Pinecone-->>Backend: Return Top K Matches
    end
    Backend->>Backend: Aggregate Scores
    Backend->>Backend: Select Top 3 Companies
    Backend->>Gemini: Send user answers + company info
    Gemini-->>Backend: Return Insight (Markdown)
    Backend-->>Frontend: Return Top 3 + AI Reasoning
    Frontend-->>User: Display Results
```

---

## 🏗️ Architecture & Tech Stack

### Backend (FastAPI)
- **Vector Search:** Pinecone (Serverless) using the `multilingual-e5-large` model.
- **Reasoning AI:** Gemini 3 Flash Preview (Optimized for JSON Selection).
- **Context Isolation:** Uses 10 separate **Namespaces** in Pinecone (one for each question).
- **Rating System:** AI-generated **1 to 5 Star Rating** for each match.

### Frontend (Next.js 14)
- **Styling:** Tailwind CSS + shadcn/ui.
- **State Management:** Zustand with Persistence.
- **Content:** React Markdown for AI reasoning display.
- **Animations:** Framer Motion.

---

## 🚀 Future Roadmap
- **Weighted Scoring:** Allow questions to have different weights based on importance.
- **Anti-Plagiarism AI:** Detect and flag generic or AI-generated user answers.
- **Voice-to-Text:** Allow users to speak their answers for a more natural experience.
- **Recruiter Dashboard:** A UI for organizations to manage their "Ideal Culture" profiles.

## 📄 Documentation
- [Backend Documentation](backend/README.md)
- [Frontend Documentation](web/README.md)
