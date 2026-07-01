---
name: start-building
description: Kicks off a new feature in an NLP or software project by creating a dedicated git branch and a spec document. Use this skill whenever the user types the slash command "/start-building" followed by a feature name (with or without a leading slash, e.g. "start-building sentiment-api" also counts). This skill handles branching off main, naming the branch feature/name, and generating a spec doc in .claude/specs/. Do not trigger this for generic git operations, generic branch creation requests, or generic "write a spec" requests that don't use the /start-building command — only trigger on this specific command.
---

# Start Building

Standardizes how a new feature is kicked off across coding sessions: one command creates an isolated git branch and a spec document to plan the work before any code is written.

## When this triggers

Only trigger on the explicit command:

```
/start-building <feature-name>
```

The feature name is whatever text follows the command (e.g. `/start-building sentiment-api` → feature name is `sentiment-api`). If the user invokes the command with no feature name, ask for one before doing anything else — do not guess.

Do not trigger this skill for general requests like "create a branch for me" or "write a spec for X" that don't use the `/start-building` command. Those are handled normally, without this workflow.

## Workflow

Execute these steps in order. Narrate each step briefly as you go so the user can follow along.

### 1. Sanitize the feature name

Convert whatever the user typed into a safe, consistent slug:
- Lowercase everything
- Replace spaces and underscores with hyphens
- Strip any characters that aren't `a-z`, `0-9`, or `-`
- Collapse repeated hyphens

Example: `Sentiment API v2` → `sentiment-api-v2`

Use this slug for both the branch suffix and the spec filename. If the sanitized name is empty, ask the user to clarify the feature name.

### 2. Check repo state

Run `git status` and `git rev-parse --is-inside-work-tree` to confirm you're inside a git repo.

- If there are uncommitted changes, stop and tell the user. Ask whether they want to commit, stash, or discard those changes before switching branches — do not silently stash or discard anything on their behalf.
- If it's not a git repo, tell the user and stop.

### 3. Sync main and branch off it

```bash
git checkout main
git pull origin main
git checkout -b feature/<slug>
```

- Branch naming convention is always `feature/<slug>` — do not deviate from this even if the user's phrasing suggests another prefix, unless they explicitly ask you to use a different one for this invocation.
- If `git pull origin main` fails (e.g. no remote, offline), warn the user, continue with local `main` as-is, and note in your summary that the branch may be behind the remote.
- If a branch named `feature/<slug>` already exists locally, tell the user and ask whether to check it out instead, or pick a different name — do not silently overwrite or delete it.

### 4. Generate the spec document

Location: `.claude/specs/<slug>.md`. Create the `.claude/specs/` directory if it doesn't exist yet (`mkdir -p .claude/specs`).

Before writing the spec, use whatever context is available in the conversation (the user's description of the feature, any prior discussion, relevant code already in the repo) to fill it in as concretely as possible. If you don't have enough information for a section, write a clearly marked placeholder (e.g. `_TODO: fill in once requirements are clearer_`) rather than inventing details — do not fabricate requirements, APIs, or acceptance criteria the user hasn't described.

Use this template:

```markdown
# Feature: <Human-readable feature name>

- **Branch:** feature/<slug>
- **Created:** <today's date>
- **Status:** Not started

## Overview

_1-3 sentences: what this feature does and why it's needed._

## Goals

- _What this feature must accomplish_

## Non-goals

- _Explicitly out of scope for this branch_

## Requirements

- _Functional and non-functional requirements_

## Technical Approach

_High-level plan: components touched, data flow, models/libraries involved, integration points._

## Acceptance Criteria

- [ ] _Concrete, testable conditions for calling this feature done_

## Open Questions

- _Anything unresolved that needs a decision before or during implementation_
```

Fill in the human-readable feature name (title-cased version of what the user typed), today's date, and as much of the rest as the available context supports.

### 5. Report back

After the branch and spec are created, summarize for the user:
- The branch name and that it's now checked out
- Whether `main` was successfully synced from remote
- The spec file path
- Any placeholders left in the spec that still need the user's input

### 6. Do not push

Do not push the new branch to GitHub and do not create any commits automatically. Leave that entirely to the user once they've started real work — this skill only sets up the branch and the spec locally.

## Notes

- This skill never pushes to a remote and never force-pushes, deletes branches, or rewrites history under any circumstances.
- If any git command fails for a reason not covered above, surface the exact error to the user rather than retrying blindly or working around it silently.