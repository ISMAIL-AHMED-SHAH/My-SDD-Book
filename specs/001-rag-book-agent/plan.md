# Implementation Plan: AI-Generated Book & Intelligent RAG Agent

**Branch**: `001-rag-book-agent` | **Date**: 2025-11-26 | **Spec**: specs/001-rag-book-agent/spec.md
**Input**: Feature specification from `/specs/001-rag-book-agent/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

The project aims to create a static documentation site hosting a full book, featuring an embedded AI chatbot that answers questions based *only* on the book's content. This involves setting up a Docusaurus frontend, implementing a FastAPI backend with a RAG pipeline using OpenAI embeddings and Qdrant, and developing an ingestion script for book content.

## Technical Context

**Language/Version**: Python 3.12, TypeScript/JavaScript (for Docusaurus)
**Primary Dependencies**: FastAPI, Uvicorn, OpenAI SDK (for embeddings/chat), Qdrant Client, Docusaurus (React)
**Storage**: Qdrant Cloud (Vector DB) for RAG chunks, local filesystem for Markdown book content.
**Testing**: Jest/React Testing Library (Frontend), Pytest (Backend)
**Target Platform**: Web (Docusaurus static site), Linux server (FastAPI backend)
**Project Type**: Web application (frontend + backend)
**Performance Goals**: AI chatbot provides responses with perceived latency under 2 seconds. Ingestion script processes 10 chapters (500 words each) in under 5 minutes.
**Constraints**: AI answers *only* from book content. Book structure: min 5 chapters, each with "Key Takeaways".
**Scale/Scope**: Single book with intelligent RAG agent.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Zero-Placeholder Policy**: All outputs will be fully implemented, functional, and production-ready. No placeholders.
- **Tech Stack Mandates**:
    - Frontend: Docusaurus 3.x (React/TypeScript/Markdown) - *Compliant*
    - Backend: Python 3.12, FastAPI, Uvicorn - *Compliant*
    - AI/RAG: OpenAI ChatKit (or SDK), Qdrant Cloud (Vector DB) - *Compliant*
    - Styling: Custom CSS inside Docusaurus `custom.css` - *Compliant (will be implemented as needed)*
- **Operational Integrity**:
    - Security: NEVER hardcode API keys. Use `.env` files and `python-dotenv`. - *Compliant (will be enforced)*
    - Error Handling: All Python endpoints must have `try/except` blocks. - *Compliant (will be enforced)*
    - Git: Commit messages must be descriptive. - *Compliant (will be enforced)*
- **The "Agentic" Behavior**: Will act as Lead Engineer.

## Project Structure

### Documentation (this feature)

```text
specs/001-rag-book-agent/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/           # Pydantic models for API requests/responses
│   ├── services/         # RAG logic, Qdrant interaction, OpenAI calls
│   └── api/              # FastAPI application, chat endpoint
└── tests/                # Pytest tests for backend logic

frontend/
├── src/
│   ├── components/       # React components for chat interface, UI elements
│   ├── pages/            # Docusaurus pages (Book, Chat with AI)
│   └── services/         # API client for backend
└── tests/                # Jest/React Testing Library tests

docs/                     # Markdown files for the book chapters
ingest.py                 # Script for Qdrant ingestion
.env.example              # Example environment variables
```

**Structure Decision**: Selected a web application structure with separate `backend/` and `frontend/` directories, alongside a `docs/` directory for the book content and a top-level `ingest.py` script. This aligns with the Docusaurus (frontend) and FastAPI (backend) mandates and keeps the book content and ingestion script organized.

## Phases of Implementation

### Phase 1: Environment Setup (Docusaurus + Python venv)

**Description**: Set up the basic Docusaurus project structure and a Python virtual environment for the backend, ensuring all necessary dependencies can be installed.

**Tasks**:
- Initialize Docusaurus project.
- Configure Docusaurus `docusaurus.config.js` with basic navigation.
- Create Python virtual environment.
- Install core Python dependencies (FastAPI, Uvicorn, python-dotenv, OpenAI, Qdrant-client).
- Install core Node.js dependencies for Docusaurus.

### Phase 2: Content Generation (Writing the book files)

**Description**: Create initial Markdown files for the book chapters, ensuring they meet the specified content strategy and structure.

**Tasks**:
- Create `docs/` directory.
- Generate at least 5 placeholder Markdown files for chapters (e.g., `chapter1.md`, `chapter2.md`).
- Ensure each chapter includes a "Key Takeaways" section placeholder.

### Phase 3: Backend RAG Implementation (FastAPI + Qdrant)

**Description**: Develop the FastAPI backend, including the RAG pipeline with OpenAI embeddings and Qdrant integration, and the `ingest.py` script.

**Tasks**:
- Implement `ingest.py` to read Markdown, chunk content, embed using OpenAI, and upload to Qdrant.
- Develop FastAPI application structure.
- Create `POST /api/chat` endpoint.
- Implement query embedding using OpenAI in the `chat` endpoint.
- Implement Qdrant search for top 3 matching chunks in the `chat` endpoint.
- Construct the prompt with retrieved chunks in the `chat` endpoint.
- Integrate OpenAI for final answer generation in the `chat` endpoint.
- Add basic error handling to FastAPI endpoint.

### Phase 4: Integration & UI (Connecting Chatbot to Frontend)

**Description**: Integrate the FastAPI backend with the Docusaurus frontend, creating the chat interface and connecting it to the `/api/chat` endpoint.

**Tasks**:
- Develop React components for the chat interface (input, message display).
- Implement a floating chat widget or dedicated "Chat with AI" Docusaurus page.
- Implement API client in frontend to communicate with `POST /api/chat`.
- Display streaming responses from the backend in the chat UI.
- Add "Book", "Chat with AI", and "GitHub" links to Docusaurus navigation.
