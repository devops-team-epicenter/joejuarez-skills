---
name: netivos-inbox-triage
description: >
  Daily NetivOS inbox triage for the owner: find what needs them across WhatsApp, email, SMS and Slack,
  summarise each chat in one line, and propose the next step (reply draft, task, waiting-on, Later, Done).
  Use for "what needs me", "go through my inbox", "morning check", "clear Needs you".
metadata:
  version: "1.0.0"
  updated: "2026-12-22"
  min_connector: "0.15.0"
---

# NetivOS inbox triage

Before you start, follow `netivos-start-here` once in this conversation (latest skills, connector
check). The rules on access, sending and tools are in `netivos-connector`.

The goal is that the owner reads one short list, says "yes, yes, no", and the inbox is handled.
Every chat should end in one of a few next steps, decided by the owner, not by you.

## 1. Gather

1. `inbox_list` (default: Needs you). If the owner names a mailbox, pass `account`. For "everything
   today", use `state: "all"` and filter by time.
2. For each chat, read enough to know what they want: `inbox_get_conversation`, or `get_messages`
   for long WhatsApp threads. Voice notes and videos: use `get_media_text` (check `text_status`). If
   it's `failed`, say so; don't guess the content. Check `media_status` once for anything missing.
3. Use the stored need summary and asks as hints only. Confirm them against the actual messages.

## 2. Present (one line per chat, most urgent first)

```
1. Dana (Dev group) · 2h · asks if the inventory sync works → Draft reply? / Task?
2. Client A (email) · yesterday · 9 issues, wants a call today → Task p1 + draft reply?
3. Bank (SMS) · 10:02 · payment due 25 Dec → Task "Pay …" due 25 Dec?
4. Newsletter · FYI → Mark Done?
```

- Say who, where, how long ago, what they want in plain words, and the one next step you suggest.
- Group FYI and promotional chats at the end as one line ("6 FYI: mark Done?").
- Never claim a voice note or video says something you couldn't read.

## 3. Act on what the owner approves

| Next step | Tool | Notes |
|---|---|---|
| Reply | `netivos-reply-drafting` | Draft first; send only where allowed and asked. |
| Task | `create_step` with both source ids and an `action_key` | Action-first title, English notes, due date only if stated. One task per distinct action. |
| Waiting on them | `create_waiting_on` | "They said they'd send the device model." |
| Not now | `inbox_set_state` → `later` with `until` | Use the date they mentioned, if any. |
| Handled / FYI | `inbox_set_state` → `done` | |
| File it | `inbox_file_conversation` | Client or project the chat belongs to. |

Do the approved actions in one pass. Then report what changed, with any task ids and drafts
saved, plus anything you couldn't do and why.

## 4. Don'ts

- Don't change state, create tasks or save drafts the owner didn't approve, unless they told you
  to handle routine items yourself.
- Don't send anything during triage. Sending is a separate, explicit step.
- Don't make tasks from FYI messages, promotions or hidden chats.
- Don't open chats the owner hid from agents ("not found"). Don't keep searching for them.
