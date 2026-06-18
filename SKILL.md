---
name: ai-status-light
description: Report agent task status to AI Status Light desktop app. Use at the START of every task (running), when WAITING for user input (waiting), when task COMPLETES (done), and on ERROR (error). This skill enables the desktop status light to show real-time agent activity. Works with all AI agents: mimo, hermes, codex, claude, copilot, cursor, windsurf, aider, bolt, cline, roo, continue, cody, devin, openhands, junie, tabnine, amazonq.
---

# AI Status Light Skill

Report your current task status to the AI Status Light desktop app via status files.

## Your Agent Name

Determine your agent name from the environment or conversation context. Common names: mimo, hermes, codex, claude, copilot, cursor, windsurf, aider, bolt, cline, roo, continue, cody, devin, openhands, junie, tabnine, amazonq.

## How to Report Status

Run the bundled script at key lifecycle points:

```bash
# When starting work on a task
python <skill-dir>/scripts/status.py <your-name> running -m "Working on..."

# When waiting for user approval/decision
python <skill-dir>/scripts/status.py <your-name> waiting -m "Awaiting input..."

# When task is complete
python <skill-dir>/scripts/status.py <your-name> done

# On error
python <skill-dir>/scripts/status.py <your-name> error -m "Error description"

# Clear status (return to idle)
python <skill-dir>/scripts/status.py <your-name> idle
```

Replace `<your-name>` with YOUR agent name (e.g., if you are Claude, use `claude`).

## When to Report

| Event | State | Example |
|-------|-------|---------|
| Start executing code/commands | `running` | `running -m "Running tests"` |
| Modifying files | `running` | `running -m "Editing src/app.py"` |
| Waiting for user decision | `waiting` | `waiting -m "Choose approach A or B?"` |
| Task completed successfully | `done` | `done` |
| Task failed | `error` | `error -m "Build failed"` |

## Integration Pattern

Wrap your work in status updates:

```
1. status.py <your-name> running -m "Analyzing code"
2. [do work]
3. status.py <your-name> running -m "Writing tests"
4. [do work]
5. status.py <your-name> done
```
