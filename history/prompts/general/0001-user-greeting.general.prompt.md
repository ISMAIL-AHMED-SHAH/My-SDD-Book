---
id: 0001
title: User Greeting
stage: general
date: 2025-11-26
surface: agent
model: claude-opus-4-5-20251101
feature: none
branch: master
user: user
command: hi
labels: ["greeting"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
tests:
---

## Prompt

hi

## Response snapshot

Hello! How can I assist you today?

## Outcome

- ✅ Impact: User was greeted and prompt was recorded.
- 🧪 Tests: none
- 📁 Files: history/prompts/general/0001-user-greeting.general.prompt.md
- 🔁 Next prompts: none
- 🧠 Reflection: Successfully recorded the first PHR for a simple user greeting.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): none
- Prompt variant (if applicable): none
- Next experiment (smallest change to try): none
