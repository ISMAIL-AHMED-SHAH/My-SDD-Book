# Feature Specification: AI-Generated Book & Intelligent RAG Agent

**Feature Branch**: `001-rag-book-agent`
**Created**: 2025-11-26
**Status**: Draft
**Input**: User description: "# 🏗️ PROJECT SPECIFICATION (THE BLUEPRINT)

## 1. Project Identity
**Project Name:** AI-Generated Book & Intelligent RAG Agent
**Book Title:** My SDD Boook
**Goal:** A static documentation site hosting a full book, featuring an embedded AI chatbot that answers questions based *only* on the book's content.

## 2. Frontend Requirements (Docusaurus)
*   **Theme:** "Classic" preset. Clean, minimalist, professional.
*   **Navigation:** Top bar must have "Book", "Chat with AI", "GitHub".
*   **Chat Interface:** A floating chat widget (bottom-right) or a dedicated "Chat" page.
    *   User inputs text.
    *   App sends request to Backend API.
    *   App displays streaming response.

## 3. Backend Requirements (FastAPI)
*   **Endpoint:** `POST /api/chat`
*   **Input:** `{ query: string, context_selection: string (optional) }`
*   **Logic (RAG Pipeline):**
    1.  Receive query.
    2.  Embed query using OpenAI `text-embedding-3-small`.
    3.  Search Qdrant Vector DB for top 3 matching book chunks.
    4.  Construct Prompt: "Answer using ONLY this context: {chunks}..."
    5.  Return answer.
*   **Ingestion Script:** A standalone script (`ingest.py`) that reads all Markdown files in `/docs`, chunks them, and uploads to Qdrant.

## 4. Content Strategy
*   **Book Structure:** 5 Chapters minimum.
*   **Style:** Educational, witty, using analogies (Matrix style).
*   **Bonus:** Each chapter must end with a "Key Takeaways" section."

## User Scenarios & Testing

### User Story 1 - Read Book Content (Priority: P1)

As a user, I want to navigate and read the book content on the static documentation site to learn about the subject matter.

**Why this priority**: This is the core functionality of the book site.

**Independent Test**: Can be fully tested by browsing the published Docusaurus site and reading chapters.

**Acceptance Scenarios**:

1.  **Given** I am on the home page, **When** I click on a chapter in the navigation, **Then** I see the content of that chapter.
2.  **Given** I am reading a chapter, **When** I scroll to the end, **Then** I see a "Key Takeaways" section for that chapter.

---

### User Story 2 - Chat with AI (Priority: P1)

As a user, I want to ask questions to an AI chatbot about the book's content and receive answers based *only* on the book to deepen my understanding.

**Why this priority**: This is the key intelligent RAG agent feature.

**Independent Test**: Can be fully tested by interacting with the chat interface and verifying answers are contextually relevant to the book.

**Acceptance Scenarios**:

1.  **Given** I am on the "Chat with AI" page (or floating widget is visible), **When** I input a question, **Then** the chat interface displays a streaming response from the AI.
2.  **Given** the AI provides an answer, **When** the answer is reviewed, **Then** the answer contains information *only* from the book's content.

---

### User Story 3 - Ingest Book Content (Priority: P2)

As a developer, I want to run a script that processes all Markdown files in the `/docs` directory, chunks them, and uploads them to a Qdrant Vector DB so the AI can use them for RAG.

**Why this priority**: This is essential for the backend RAG functionality to work correctly.

**Independent Test**: Can be fully tested by running the `ingest.py` script and verifying that the Qdrant DB contains the processed book chunks.

**Acceptance Scenarios**:

1.  **Given** Markdown files exist in `/docs`, **When** I run `ingest.py`, **Then** the script completes without errors and populates the Qdrant Vector DB.
2.  **Given** the Qdrant Vector DB is populated, **When** I inspect its contents, **Then** I see chunks derived from the book's Markdown files.

---

### Edge Cases

- What happens when a user asks a question not covered by the book's content? The AI should respond that it can only answer based on the provided context.
- How does the system handle an empty query from the user? The chat interface should prompt the user for a valid query.
- What happens if the `ingest.py` script encounters malformed Markdown files? The script should log errors and skip the problematic files, continuing with valid ones.

## Requirements

### Functional Requirements

- **FR-001**: The system MUST host a static documentation site using Docusaurus 3.x.
- **FR-002**: The frontend MUST implement the "Classic" Docusaurus theme.
- **FR-003**: The frontend navigation bar MUST include "Book", "Chat with AI", and "GitHub" links.
- **FR-004**: The frontend MUST provide a chat interface (floating widget or dedicated page) for user interaction.
- **FR-005**: The frontend chat interface MUST send user queries to the backend `POST /api/chat` endpoint.
- **FR-006**: The frontend chat interface MUST display streaming responses from the backend.
- **FR-007**: The backend MUST expose a `POST /api/chat` endpoint that accepts `{ query: string, context_selection: string (optional) }`.
- **FR-008**: The backend `POST /api/chat` endpoint MUST embed the user query using OpenAI `text-embedding-3-small`.
- **FR-009**: The backend `POST /api/chat` endpoint MUST search Qdrant Vector DB for the top 3 matching book chunks.
- **FR-010**: The backend `POST /api/chat` endpoint MUST construct a prompt using the retrieved chunks and instruct the AI to "Answer using ONLY this context: {chunks}...".
- **FR-011**: The backend `POST /api/chat` endpoint MUST return the AI's answer.
- **FR-012**: The backend MUST include an `ingest.py` script to read, chunk, and upload Markdown files from `/docs` to Qdrant.
- **FR-013**: The book content MUST be structured into a minimum of 5 chapters.
- **FR-014**: Each book chapter MUST end with a "Key Takeaways" section.

### Key Entities

-   **Book Content**: Markdown files in `/docs` representing chapters and their content.
-   **Book Chunks**: Smaller, semantically relevant portions of the book content used for embedding and RAG.
-   **User Query**: Text input from the user to the AI chatbot.
-   **AI Response**: Text output from the AI chatbot based on the query and book context.

## Success Criteria

### Measurable Outcomes

-   **SC-001**: Users can successfully navigate to and view all book chapters on the Docusaurus site.
-   **SC-002**: The AI chatbot provides relevant answers to 90% of book-related queries, using *only* the provided book context.
-   **SC-003**: The `ingest.py` script successfully processes all Markdown files in `/docs` and populates the Qdrant DB within 5 minutes for a book of 10 chapters (average 500 words per chapter).
-   **SC-004**: The chat interface displays AI responses with a perceived latency of less than 2 seconds for typical queries.
-   **SC-005**: All mandated navigation links ("Book", "Chat with AI", "GitHub") are present and functional.
