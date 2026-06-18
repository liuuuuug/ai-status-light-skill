---
name: ai-status-light
description: Report agent task status to AI Status Light desktop app. Use at the START of every task (running), when WAITING for user input (waiting), when task COMPLETES (done), and on ERROR (error). This skill enables the desktop status light to show real-time agent activity.
---

# AI Status Light Skill

Report your current task status to the AI Status Light desktop app via status files.

## Status Directory

`~/.ai-status-light/status/`

## How to Report Status

Run the bundled script at key lifecycle points:

```bash
# When starting work on a task
python <skill-dir>/scripts/status.py <agent-name> running -m "Working on..."

# When waiting for user approval/decision
python <skill-dir>/scripts/status.py <agent-name> waiting -m "Awaiting input..."

# When task is complete
python <skill-dir>/scripts/status.py <agent-name> done

# On error
python <skill-dir>/scripts/status.py <agent-name> error -m "Error description"

# Clear status (return to idle)
python <skill-dir>/scripts/status.py <agent-name> idle
```

Replace `<agent-name>` with: mimo, hermes, codex, claude, copilot, cursor, windsurf, aider, bolt, cline, roo, continue, cody, devin, openhands, junie, tabnine, or amazonq.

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
1. status.py mimo running -m "Analyzing code"
2. [do work]
3. status.py mimo running -m "Writing tests"
4. [do work]
5. status.py mimo done
```
