# Brain

Brain is a local collection of Markdown notes for project context, decisions, workflows, and session handoffs. Open the directory as an Obsidian vault, or use any Markdown editor.

## Quickstart

From an editable Autovem AgentFleet installation, initialize a directory for your notes. Use a directory outside your public project checkout for private work.

```sh
agentfleet brain init ../team-brain
agentfleet brain daily ../team-brain
agentfleet brain daily ../team-brain --date 2026-12-01
```

The initializer creates the starter directory structure and fills in missing template notes. Running it again preserves existing files. The daily command uses the local date unless you give it a date, and returns the path to the note. It preserves the contents of a note that already exists.

## Starting a session

1. Read `00_Home.md` and the one master note for your task. Keep boot reads within 3 files and 25 KB.
2. Use `01_Guidance/` for rules, `02_Projects/` for project context, `03_Workflows/` for reusable procedures, and `04_Products/` for product notes.
3. Use `05_Fleet/` for fleet decisions and `06_Daily/` for session records. Store superseded material in `07_Archive/`.

## Closing a session

Use the [session close template](../fleet_templates/Brain/_templates/session-close.md) to record evidence, checks, and the next owner in today's note. The orchestrator adds one `PILOT` entry with the actual boot file count and size. The [decision](../fleet_templates/Brain/_templates/decision.md) and [workflow](../fleet_templates/Brain/_templates/workflow.md) templates support reusable project knowledge.

The commands read and write local Markdown only. Keep confidential notes, credentials, and personal information in storage with access controls.

[عرض القالب](../fleet_templates/Brain/00_Home.md) · [دليل الاستخدام بالعربية](../USER_GUIDE.md)
