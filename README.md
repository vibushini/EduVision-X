# EduVision X

EduVision X is an AI-powered learning platform combining a RAG pipeline, multimodal
document understanding, agentic tutoring, quizzes/flashcards, and learning analytics.

## Project Structure

- `frontend/` - React + Vite + TypeScript client application
- `backend/` - FastAPI application (routers, controllers, services, models)
- `ai_engine/` - Core AI engines (transformer, embedding, retrieval, agent, multimodal, explainability)
- `rag/` - Retrieval-Augmented Generation pipeline (loaders, chunkers, embeddings, retrievers, pipelines)
- `vector_store/` - FAISS-backed vector store
- `agents/` - Agentic tutoring system (planner, retrieval, reasoning, tutor, quiz, flashcard, assignment, exam agents) with an orchestrator and tools
- `multimodal/` - PDF, image, OCR, and handwritten notes processing
- `explainability/` - Learning explainers and dashboard visualizations
- `feedback_learning/` - Feedback collection, ranking, and reward modeling
- `finetuning/` - Dataset prep, training, and LoRA configuration utilities
- `database/` - SQLAlchemy base, engine, session, and migrations
- `configs/` - Centralized application configuration
- `deployment/` - Docker, Compose, nginx, and Kubernetes deployment assets
- `datasets/`, `models/`, `docs/`, `logs/`, `scripts/`, `tests/` - supporting directories

## Getting Started

```bash
# Backend
pip install -r requirements.txt
cp .env.example .env
make run-backend

# Frontend
cd frontend
npm install
npm run dev
```

## Status

This repository is currently a project scaffold. Modules contain stubbed
classes/functions marked with `TODO` comments, ready to be implemented.
