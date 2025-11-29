# Development Tasks: AI-Generated Book & Intelligent RAG Agent

**Feature Branch**: `001-rag-book-agent` | **Date**: 2025-11-26 | **Spec**: specs/001-rag-book-agent/spec.md

## Implementation Strategy

This project will be implemented incrementally, prioritizing core functionalities first. Each User Story is designed to be an independently testable and deployable unit. We will focus on getting a minimal viable product (MVP) working for each story before adding enhancements.

## Dependencies

User Story 1 (Read Book Content) has a dependency on Phase 1 (Environment Setup) and Phase 2 (Content Generation).
User Story 3 (Ingest Book Content) has a dependency on Phase 1 (Environment Setup) and Phase 2 (Content Generation).
User Story 2 (Chat with AI) has a dependency on Phase 1 (Environment Setup), Phase 2 (Content Generation), and User Story 3 (Ingest Book Content).

## Phase 1: Environment Setup (Docusaurus + Python venv)

**Description**: Set up the basic Docusaurus project structure and a Python virtual environment for the backend, ensuring all necessary dependencies can be installed.

- [X] T001 Initialize Docusaurus project in `frontend/`
- [X] T002 Configure Docusaurus `docusaurus.config.js` with basic navigation in `frontend/docusaurus.config.js`
- [X] T003 Create Python virtual environment in `backend/`
- [X] T004 Install core Python dependencies (FastAPI, Uvicorn, python-dotenv, OpenAI, Qdrant-client) in `backend/requirements.txt`
- [X] T005 Install core Node.js dependencies for Docusaurus in `frontend/package.json`

## Phase 2: Content Generation (Writing the book files)

**Description**: Create initial Markdown files for the book chapters, ensuring they meet the specified content strategy and structure.

- [X] T006 Create `docs/` directory
- [X] T007 Generate at least 5 placeholder Markdown files for chapters (e.g., `docs/chapter1.md`, `docs/chapter2.md`)
- [X] T008 Ensure each chapter includes a "Key Takeaways" section placeholder in `docs/*.md`

## Phase 3: Backend RAG Implementation (FastAPI + Qdrant)

### User Story 3 - Ingest Book Content (Priority: P2)

**Goal**: As a developer, I want to run a script that processes all Markdown files in the `/docs` directory, chunks them, and uploads them to a Qdrant Vector DB so the AI can use them for RAG.

**Independent Test**: Can be fully tested by running the `ingest.py` script and verifying that the Qdrant DB contains the processed book chunks.

- [X] T009 [US3] Implement `ingest.py` to read Markdown, chunk content, embed using OpenAI, and upload to Qdrant in `ingest.py`

### User Story 2 - Chat with AI (Priority: P1)

**Goal**: As a user, I want to ask questions to an AI chatbot about the book's content and receive answers based *only* on the book to deepen my understanding.

**Independent Test**: Can be fully tested by interacting with the chat interface and verifying answers are contextually relevant to the book.

- [X] T010 [US2] Develop FastAPI application structure in `backend/main.py`
- [X] T011 [P] [US2] Create `POST /api/chat` endpoint in `backend/main.py`
- [X] T012 [P] [US2] Implement query embedding using OpenAI in the `chat` endpoint in `backend/main.py`
- [X] T013 [P] [US2] Implement Qdrant search for top 3 matching chunks in the `chat` endpoint in `backend/main.py`
- [X] T014 [P] [US2] Construct the prompt with retrieved chunks in the `chat` endpoint in `backend/main.py`
- [X] T015 [P] [US2] Integrate OpenAI for final answer generation in the `chat` endpoint in `backend/main.py`
- [X] T016 [US2] Add basic error handling to FastAPI endpoint in `backend/main.py`

## Phase 4: Integration & UI (Connecting Chatbot to Frontend)

### User Story 1 - Read Book Content (Priority: P1)

**Goal**: As a user, I want to navigate and read the book content on the static documentation site to learn about the subject matter.

**Independent Test**: Can be fully tested by browsing the published Docusaurus site and reading chapters.

- [X] T017 [US1] Add "Book", "Chat with AI", and "GitHub" links to Docusaurus navigation in `frontend/docusaurus.config.js`

### User Story 2 - Chat with AI (Priority: P1)

**Goal**: As a user, I want to ask questions to an AI chatbot about the book's content and receive answers based *only* on the book to deepen my understanding.

**Independent Test**: Can be fully tested by interacting with the chat interface and verifying answers are contextually relevant to the book.

- [X] T018 [P] [US2] Develop React components for the chat interface (input, message display) in `frontend/src/components/ChatWidget.tsx`
- [X] T019 [P] [US2] Implement a floating chat widget or dedicated "Chat with AI" Docusaurus page in `frontend/src/pages/chat.tsx` (or `frontend/src/theme/Layout/index.js` for floating widget)
- [X] T020 [P] [US2] Implement API client in frontend to communicate with `POST /api/chat` in `frontend/src/services/chat_api.ts`
- [X] T021 [US2] Display streaming responses from the backend in the chat UI in `frontend/src/components/ChatWidget.tsx`
