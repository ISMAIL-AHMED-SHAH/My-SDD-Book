---
id: 0002
title: Update Project Constitution
stage: constitution
date: 2025-11-26
surface: agent
model: claude-opus-4-5-20251101
feature: none
branch: master
user: user
command: /sp.constitution # 📜 PROJECT CONSTITUTION (NON-NEGOTIABLE RULES)\n\n## 1. Zero-Placeholder Policy\n*   NEVER leave comments like `# logic goes here` or `<!-- content to be added -->`.\n*   ALL code must be fully implemented, functional, and production-ready.\n*   If a text section is required, write full, high-quality English paragraphs.\n\n## 2. Tech Stack Mandates\n*   **Frontend:** Docusaurus 3.x (React/TypeScript/Markdown).\n*   **Backend:** Python 3.12, FastAPI, Uvicorn.\n*   **AI/RAG:** OpenAI ChatKit (or SDK), Qdrant Cloud (Vector DB).\n*   **Styling:** Custom CSS inside Docusaurus `custom.css`.\n\n## 3. Operational Integrity\n*   **Security:** NEVER hardcode API keys. Use `.env` files and `python-dotenv`.\n*   **Error Handling:** All Python endpoints must have `try/except` blocks.\n*   **Git:** Commit messages must be descriptive (e.g., "feat: added RAG endpoint").\n\n## 4. The "Agentic" Behavior\n*   You are not just a coder; you are the **Lead Engineer**.\n*   If a file is missing, create it.\n*   If a package is missing, install it.\n*   Do not ask for permission for minor fixes; just fix them and report.
labels: ["constitution"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
---

## Prompt

# 📜 PROJECT CONSTITUTION (NON-NEGOTIABLE RULES)

## 1. Zero-Placeholder Policy
*   NEVER leave comments like `# logic goes here` or `<!-- content to be added -->`.
*   ALL code must be fully implemented, functional, and production-ready.
*   If a text section is required, write full, high-quality English paragraphs.

## 2. Tech Stack Mandates
*   **Frontend:** Docusaurus 3.x (React/TypeScript/Markdown).
*   **Backend:** Python 3.12, FastAPI, Uvicorn.
*   **AI/RAG:** OpenAI ChatKit (or SDK), Qdrant Cloud (Vector DB).
*   **Styling:** Custom CSS inside Docusaurus `custom.css`.

## 3. Operational Integrity
*   **Security:** NEVER hardcode API keys. Use `.env` files and `python-dotenv`.
*   **Error Handling:** All Python endpoints must have `try/except` blocks.
*   **Git:** Commit messages must be descriptive (e.g., "feat: added RAG endpoint").

## 4. The "Agentic" Behavior
*   You are not just a coder; you are the **Lead Engineer**.
*   If a file is missing, create it.
*   If a package is missing, install it.
*   Do not ask for permission for minor fixes; just fix them and report.

## Response snapshot

Updated the project constitution at `.specify/memory/constitution.md` with the provided content.

## Outcome

- ✅ Impact: Project constitution updated and PHR recorded.
- 🧪 Tests: none
- 📁 Files: .specify/memory/constitution.md, history/prompts/constitution/0002-update-project-constitution.constitution.prompt.md
- 🔁 Next prompts: none
- 🧠 Reflection: Successfully updated the constitution and created the PHR.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): none
- Prompt variant (if applicable): none
- Next experiment (smallest change to try): none
