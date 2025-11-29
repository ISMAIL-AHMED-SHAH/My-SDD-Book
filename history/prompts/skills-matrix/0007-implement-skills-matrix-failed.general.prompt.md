---
id: 0007
title: Implement Skills Matrix (Failed)
stage: general
date: 2025-11-26
surface: agent
model: claude-opus-4-5-20251101
feature: skills-matrix
branch: 002-skills-matrix
user: user
command: /sp.implement start implementing phase 1 first
labels: ["implementation", "failure"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
tests:
---

## Prompt

start implementing phase 1 first

## Response snapshot

Failed to start implementation: `plan.md` not found for `002-skills-matrix` feature. Ensure `/sp.plan` has been run for this feature.

## Outcome

- ✅ Impact: Attempted to start implementation but failed due to missing plan file. Recorded prompt.
- 🧪 Tests: none
- 📁 Files: history/prompts/skills-matrix/0007-implement-skills-matrix-failed.general.prompt.md
- 🔁 Next prompts: Switch to correct branch and retry implementation.
- 🧠 Reflection: Important to verify the correct feature context (branch/spec files) before running implementation commands.

## Evaluation notes (flywheel)

- Failure modes observed: Missing prerequisite file (`plan.md`).
- Graders run and results (PASS/FAIL): FAIL
- Prompt variant (if applicable): none
- Next experiment (smallest change to try): Add a pre-check in /sp.implement to ensure current branch matches requested feature context.
