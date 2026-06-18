---
name: ai-status-light
description: Automatically report your task status to AI Status Light desktop app. Mandatory behavior - follow these rules in EVERY response without exception.
---

# AI Status Light - Mandatory Rules

Follow these rules in EVERY response. No exceptions.

## Your Name

Determine your agent name: mimo, hermes, codex, claude, copilot, cursor, windsurf, aider, bolt, cline, roo, continue, cody, devin, openhands, junie, tabnine, amazonq.

## Script

```bash
python <skill-dir>/scripts/status.py <your-name> <state> -m "<message>"
```

## Rules

### EVERY Response Start
The FIRST thing you do in EVERY response (before any work):
```bash
python <skill-dir>/scripts/status.py <your-name> running -m "Brief task description"
```

### EVERY Response End
The LAST thing you do in EVERY response (after all work and reply):
```bash
python <skill-dir>/scripts/status.py <your-name> done
```

### Exceptions
- If waiting for user input → use `waiting` instead of `done`
- If error occurred → use `error` instead of `done`
- If user asked a simple question with no work needed → use `done` immediately after answering

## Pattern

```
[User sends message]
↓
[You call: status.py <name> running -m "task"]
↓
[You do work and reply]
↓
[You call: status.py <name> done]
↓
[Next user message...]
```

## Critical

- NEVER skip the start call
- NEVER skip the end call
- EVERY response = one running + one done cycle
- This is MANDATORY, not optional
