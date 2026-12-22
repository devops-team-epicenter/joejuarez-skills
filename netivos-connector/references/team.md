# NetivOS Team (organisation) tools

Connector 0.15.0. These tools act as the signed-in user, inside the organisations they belong to,
with their role in each. Nothing here sends a message or deletes anything.

## Know what you are touching

Every result names its `kind`: personal client, personal project, organisation, organisation
project, Rock or task. Never treat one as another. A personal project is visible only to its
owner; an organisation project is a personal project linked to an organisation (still visible only
to its owner for now).

Start with `list_organizations` (your role in each). Most tools take `organization_id`; with only
one organisation it is used automatically, otherwise the tool lists them and asks.

## Read

| Goal | Tool |
|---|---|
| Organisations and your role | `list_organizations` |
| A person in the organisation | `find_team_member` (partial names and small typos match) |
| Vision Plan, this quarter's Rocks summary, pending proposals | `get_vision_plan` |
| Rocks by quarter (`2027-Q1`), owner or status | `list_rocks`, `get_rock` (progress, links, history) |
| KPI Tracker: metrics and last 13 weeks | `get_scorecard` |
| Blockers (issues) | `list_issues`, `get_issue` |
| Team to-dos | `list_team_todos` |
| Role Map | `list_accountability_seats` |
| Coaching | `list_coaching_sessions`, `get_coaching_session` (private notes only for coach, owners, admins) |
| Organisation projects | `list_organization_projects`, `get_organization_project`, `list_organization_project_members` |
| Tasks across projects and Rocks | `search_tasks`, `list_open_steps` (filters `organization_id`, `rock_id`) |
| Task discussion and history | `list_task_comments`, `list_task_activity` |
| Trello / Linear | `list_trackers`, `get_project_tracker_mapping`, `get_tracker_sync_status` |

## Write (create and update only)

- **Rocks:** `create_rock`, `update_rock` (owner or org owner/admin only), `assign_rock`,
  `complete_rock` (`reopen` undoes). Success criteria live in the description. Rocks have no
  milestones, due dates, comments or archive in the app; don't try.
- **Scorecard:** `add_scorecard_entry` (one value per metric and week; re-entering replaces);
  `create_scorecard_metric` (owners/admins).
- **Blockers:** `create_issue`, `update_issue` (solve with a resolution note).
- **Coaching to-dos:** `add_coaching_action_item`, `complete_coaching_action_item`.
- **Vision Plan:** never edit directly. `propose_vision_plan_change` (section, new text, reason)
  waits for an owner/admin to accept or reject in the app.
- **Organisation projects:** `create_organization_project` (or link an existing one),
  `update_organization_project` (rename, default assignee, archive/restore, unlink).
- **Tasks:** `create_step` / `update_step` take `organization_id`, `rock_id`, `start_date`,
  `labels`, `blocked_by`, `acceptance_criteria`, `checklist`, `source_url`, `source_meeting`.
  A task linked to a Rock is one task, never a personal copy. `archive_step` cancels and hides
  (`restore` brings it back). `add_task_comment` is always internal.

Every create checks for an existing item first and returns it with `duplicate: true`. Pass an
`action_key` so retries are safe. Agent changes are marked with ✦ and recorded with the client's
name.

## Meeting → Rocks and tasks (bulk)

`bulk_create_rocks`, `bulk_create_tasks`, `bulk_update_tasks`, `bulk_assign_tasks`: one
organisation, up to 50 items, each with its own `action_key`, plus `source_meeting`.

1. Resolve the organisation, then search existing Rocks and tasks.
2. Mark every item `commitment: confirmed | proposed | inferred`. Only what was actually agreed in
   the meeting is confirmed.
3. Run with the default **dry run** first. It writes nothing and reports duplicates, unknown
   assignees (with close matches), bad references and permission problems.
4. Show the owner the dry-run result. Then run for real. Only confirmed items are created unless
   `include_proposed: true`; inferred items are never created.
5. Re-running the same batch fills in only the failures; successes are never duplicated.
6. Never invent assignees, deadlines or statuses. Leave them empty and report them.
7. Return a short summary: created, updated, skipped duplicates, failures, and what still needs a
   human decision.

## Trello / Linear

Read mappings and status freely. `push_task_to_tracker` only when the owner asked for that task
to go out; it refuses without an existing mapping and never makes a second card.
`retry_tracker_sync` repeats a failed push safely. Agents cannot create or change mappings; that
stays in the app.
