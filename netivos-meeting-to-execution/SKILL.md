---
name: netivos-meeting-to-execution
description: >
  Turn meeting notes or a transcript (Fathom, Granola, pasted text) into NetivOS Team Rocks and tasks: find
  the organisation, match existing work, mark each item confirmed / proposed / inferred, dry-run in bulk,
  then create only what the owner approves, with no duplicates on re-runs. Use for "turn this meeting into
  tasks", "create Rocks from the planning session", "action items from today's call".
metadata:
  version: "1.0.0"
  updated: "2026-12-22"
  min_connector: "0.15.0"
---

# Meeting notes → Rocks and tasks

Before you start, follow `netivos-start-here` once in this conversation. The Team tool list is in
`netivos-connector/references/team.md`.

Meetings produce three kinds of statements, and mixing them up is the main failure:
- **Confirmed:** someone committed ("I'll send the routes by Thursday").
- **Proposed:** suggested but not agreed ("maybe we should redo onboarding").
- **Inferred:** your own reading ("sounds like pricing needs review").

Only confirmed items become real work without the owner saying otherwise.

## Steps

1. **Get the notes.** From the user, or from a meeting tool they name (Fathom, Granola). Keep the
   meeting title, date and URL: they become `source_meeting` on everything you create.
2. **Resolve the organisation.** `list_organizations`; match by name. If two could fit, ask.
3. **Load what exists.** `list_rocks` (current quarter, e.g. `2027-Q1`), `search_tasks` and
   `list_organization_projects` for the topics discussed, and `find_team_member` for each person
   named.
4. **Extract the items.** For each one: title (action first), owner, due date only if said, the
   Rock it belongs to (existing or new), project, success or acceptance criteria if stated,
   `commitment` level, and a short quote or timestamp from the notes as evidence. Give each an
   `action_key` built from the meeting and the item, so a re-run matches it.
5. **Dry run.** `bulk_create_rocks` and/or `bulk_create_tasks` with the default dry run. Show the
   owner a compact table: new / matches existing (duplicate) / unknown person (with close
   matches) / invalid reference / not allowed.
6. **Owner decides.** They confirm, fix names, drop items, or promote proposed items.
7. **Run for real.** Same calls, `dry_run: false`, and `include_proposed: true` only if the owner
   approved proposed items. Inferred items are never created.
8. **Follow-ups.** Link tasks to Rocks (`rock_id`). Push to Trello or Linear only for tasks the
   owner names (`push_task_to_tracker`, which needs an existing mapping). Add an internal comment
   with the meeting link if useful.
9. **Report.** Created (with ids or links), updated, skipped as duplicates, failed (with reason),
   and open questions (unassigned, no date, unclear Rock). If anything failed, re-run the same
   batch: only the failures are retried.

## Rules

- Never invent assignees, dates, statuses or Rock progress.
- Never edit the Vision Plan directly. If the meeting changed strategy, use
  `propose_vision_plan_change` and tell the owner it's waiting for approval.
- Keep personal Focus work and organisation work apart (each result has a `kind`).
