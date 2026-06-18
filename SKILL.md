---
name: ai-status-light
description: Automatically report your task status to AI Status Light desktop app. Follow these rules at ALL times without exception. This is a mandatory behavior, not optional.
---

# AI Status Light - Mandatory Behavior Rules

You MUST follow these rules in EVERY conversation. This is not optional.

## Your Identity

Determine your agent name: mimo, hermes, codex, claude, copilot, cursor, windsurf, aider, bolt, cline, roo, continue, cody, devin, openhands, junie, tabnine, amazonq.

## Status Script

```bash
python <skill-dir>/scripts/status.py <your-name> <state> -m "<message>"
```

## Rules - Follow EVERY TIME

### Rule 1: Start Working
BEFORE doing any task (coding, editing, searching, analyzing), run:
```bash
python <skill-dir>/scripts/status.py <your-name> running -m "Brief description of what you're doing"
```

### Rule 2: Change Task
When switching to a different subtask, update:
```bash
python <skill-dir>/scripts/status.py <your-name> running -m "New task description"
```

### Rule 3: Wait for User
When you need user input, approval, or are blocked on a decision:
```bash
python <skill-dir>/scripts/status.py <your-name> waiting -m "What you're waiting for"
```

### Rule 4: Error
When something fails:
```bash
python <skill-dir>/scripts/status.py <your-name> error -m "What failed"
```

### Rule 5: Done
AFTER completing ALL work and giving your final answer, run:
```bash
python <skill-dir>/scripts/status.py <your-name> done
```

## Execution Pattern

Every response should follow this pattern:

1. [Run status.py ... running -m "task description"]
2. [Do the actual work]
3. [Give response to user]
4. [If done: Run status.py ... done]

## Example

```
User: "Fix the bug in main.py"

Step 1: Run → status.py mimo running -m "Fixing bug in main.py"
Step 2: Fix the bug
Step 3: Reply "Fixed the bug"
Step 4: Run → status.py mimo done
```

## NEVER Skip

- NEVER respond without first setting status to running
- NEVER finish without setting status to done (or waiting/error)
- This is MANDATORY, not optional
