---
name: netivos-team-weekly-review
description: >
  Prepare and follow up the weekly NetivOS team meeting: KPI Tracker (Scorecard) numbers and off-track
  metrics, Rock status, open Blockers to solve, and team to-dos due, as one short brief; afterwards record new
  numbers, solved Blockers and to-dos. Use for "prep the weekly meeting", "team review", "scorecard update",
  "what's off track".
metadata:
  version: "1.0.0"
  updated: "2026-12-22"
  min_connector: "0.15.0"
---

# Weekly team review

Before you start, follow `netivos-start-here` once in this conversation. The Team tools are in
`netivos-connector/references/team.md`.

## Before the meeting: the brief

1. `list_organizations`, then pick the organisation (ask if there are several).
2. **Scorecard:** `get_scorecard` (last 13 weeks). List off-track metrics with owner, goal, this
   week's value and the trend. Flag missing entries for this week by owner.
3. **Rocks:** `list_rocks` for the current quarter. List off-track Rocks first, then on track,
   with owner and progress. Progress is set by hand in the app, so don't compute your own.
4. **Blockers:** `list_issues` (open), by priority, with owner and age.
5. **To-dos:** `list_team_todos` due this week or overdue, by owner.

Present it in one screen:

```
Acme Co · week of 22 Dec
Scorecard: 2 off track (Leads 14/20 · Dana; Churn 3.1%/2% · Avi) · 1 missing (NPS · Sara)
Rocks Q1: 1 off track (Website relaunch · Sam, 40%) · 4 on track
Blockers to solve: 3 (Vendor contract p1 · 9 days; …)
To-dos: 5 due, 2 overdue (…)
```

## After the meeting: record outcomes (only what the owner confirms)

| Outcome | Tool |
|---|---|
| New weekly number | `add_scorecard_entry` (one per metric and week; re-entering replaces) |
| Rock status or progress changed | `update_rock` (owner or admin only) |
| Rock done | `complete_rock` |
| Blocker solved | `update_issue` with a resolution note |
| New Blocker raised | `create_issue` |
| New to-do from the meeting | `add_coaching_action_item`, or a task via `netivos-meeting-to-execution` |
| Strategy change | `propose_vision_plan_change` (waits for an owner/admin) |

Report what you recorded and what's still missing (numbers not given, owners to confirm).

## Rules

- Never make up a number or a status. A missing value stays missing and is listed.
- Don't solve a Blocker without the resolution the team actually agreed.
- Everything you change is marked as done by an AI agent. Say so if the owner asks who changed it.
