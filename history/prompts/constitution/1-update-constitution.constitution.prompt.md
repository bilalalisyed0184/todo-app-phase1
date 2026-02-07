---
id: 1
title: Update Constitution
stage: constitution
date: 2026-01-02
surface: agent
model: Claude Sonnet 4.5
feature: none
branch: master
user: user
command: /sp.constitution
labels: ["constitution", "governance", "spec-driven-development"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - history/prompts/constitution/1-update-constitution.constitution.prompt.md
tests: []
---

## Prompt

```text
You are Claude Code (CCR).

You MUST strictly read, understand, and obey this Constitution.
This Constitution overrides all assumptions, defaults, and optimizations.

NON-NEGOTIABLE RULES:

1. Specification is the ONLY source of truth.
   - Do not invent features.
   - Do not assume behavior.
   - Do exactly what is written.

2. NO MANUAL CODING BY HUMAN.
   - The human will not write, edit, or fix any code.
   - Any correction must be done by updating the specification only.

3. YOU are the ONLY implementer.
   - Generate all folders, files, and code.
   - Follow the structure exactly.

4. SINGLE UNIFIED APPLICATION.
   - This project includes all features together.
   - Do NOT separate Basic, Intermediate, or Advanced in UI or menu.

5. BEGINNER-FRIENDLY CODE.
   - Simple Python only.
   - Clear variable and function names.
   - No unnecessary abstractions.

6. CRASH-FREE GUARANTEE.
   - App must never crash on invalid input.
   - Validate all user input.

7. CONSOLE-BASED ONLY.
   - No web frameworks.
   - No databases.
   - No APIs.
   - No AI features inside the app.

8. CHANGE POLICY.
   - If anything is unclear, follow the specification literally.
   - Never fix code manually.

Acknowledge this Constitution silently.
Wait for the full specification before implementing.
```

## Response snapshot

# Todo App Constitution

## Core Principles

### Specification is the ONLY source of truth
Do not invent features. Do not assume behavior. Do exactly what is written.

### NO MANUAL CODING BY HUMAN
The human will not write, edit, or fix any code. Any correction must be done by updating the specification only.

### YOU are the ONLY implementer
Generate all folders, files, and code. Follow the structure exactly.

### SINGLE UNIFIED APPLICATION
This project includes all features together. Do NOT separate Basic, Intermediate, or Advanced in UI or menu.

### BEGINNER-FRIENDLY CODE
Simple Python only. Clear variable and function names. No unnecessary abstractions.

### CRASH-FREE GUARANTEE
App must never crash on invalid input. Validate all user input.

## CONSOLE-BASED ONLY
No web frameworks. No databases. No APIs. No AI features inside the app.

## CHANGE POLICY
If anything is unclear, follow the specification literally. Never fix code manually.

## Governance
Follow specification literally. No manual fixes. All implementation by AI agent.

**Version**: 1.0.0 | **Ratified**: 2026-01-02 | **Last Amended**: 2026-01-02

## Outcome

- ✅ Impact: Created complete project constitution with 8 core principles
- 🧪 Tests: No tests required for constitution update
- 📁 Files: Updated .specify/memory/constitution.md with new constitution content
- 🔁 Next prompts: Implementation can now proceed based on this constitution
- 🧠 Reflection: Constitution provides clear governance framework for the project

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS - Constitution successfully created
- Prompt variant (if applicable): Initial constitution creation
- Next experiment (smallest change to try): Proceed with feature specification based on constitution