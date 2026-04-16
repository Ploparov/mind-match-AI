# MindMatch AI: Project Context

MindMatch AI is an AI-powered platform designed to match job seekers with organizations based on "perspective alignment" (Culture Fit and Vision). Instead of traditional resume-based matching, the system uses a 10-question survey to measure alignment between a user's values and a company's ideal culture.

## Project Overview

- **Core Concept:** Perspective matching through 10 open-ended questions.
- **Target Audience:** Job seekers and organizations looking for cultural alignment.
- **Key Features:**
  - AI-driven analysis of Thai text using Vector Search.
  - Deep reasoning and justification for matches provided by Gemini 1.5 Pro.
  - Interactive UI with "Choice Bubbles" and progress tracking.

## Tech Stack

- **Frontend:** Next.js 14+, Tailwind CSS, shadcn/ui.
- **Backend:** FastAPI (Python 3.10+).
- **Vector Database:** Pinecone (Serverless) using the Inference API.
- **Embedding Model:** `multilingual-e5-large` (Thai language optimized).
- **Reasoning AI:** Gemini 1.5 Pro.

## Directory Structure

- `backend/`: Python FastAPI application (Currently empty).
- `web/`: Next.js frontend application (Currently empty).
- `Model.md`: Details on embedding strategy and chunking.
- `Project Specification.md`: Core system requirements and workflow.
- `Technical Specification.md`: Technical architecture and API definitions.
- `Summary.md`: Project summary and Thai language optimization details.

## Building and Running

### Backend (FastAPI)
- **Installation:** `pip install -r requirements.txt` (TODO: Create file)
- **Run Development:** `uvicorn main:app --reload` (TODO: Verify entry point)
- **Test:** `pytest`

### Web (Next.js)
- **Installation:** `npm install`
- **Run Development:** `npm run dev`
- **Build:** `npm run build`
- **Lint:** `npm run lint`

## Development Conventions

- **Thai Language Optimization:** Use `multilingual-e5-large` via Pinecone Inference. For short answers, use Prefix Padding (e.g., `query: Perspective on [Category]: [Answer]`) to improve context.
- **Vector Search:** Always use Metadata Filtering (`question_no`) in Pinecone to ensure comparisons are made within the same question category.
- **Frontend Persistence:** Implement LocalStorage caching for survey answers to allow users to resume progress.
- **API Design:** 
    - `GET /api/questions`: Retrieve the 10 questions.
    - `POST /api/submit`: Submit answers and receive Top N matches with AI reasoning.
