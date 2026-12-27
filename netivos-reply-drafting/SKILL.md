---
name: netivos-reply-drafting
description: >
  Write replies in NetivOS chats (WhatsApp, email) the way the owner would: in the chat's language (often
  Hebrew or English), short, as a quote-reply when it helps, with files attached when asked, and sent only
  where the owner allows. Use for "reply to…", "draft an answer", "answer in Hebrew", "send it".
metadata:
  version: "1.2.0"
  updated: "2026-12-27"
  min_connector: "0.20.0"
---

# NetivOS reply drafting

Before you start, follow `netivos-start-here` once in this conversation. Access and sending rules
are in `netivos-connector`.

## 1. Understand the chat

- Read the latest messages (`inbox_get_conversation`, or `get_messages` for WhatsApp threads),
  including voice-note and video text (`get_media_text`).
- Note the chat's language and tone, who asked what, and what the owner already promised.
- For an email, check which mailbox it's in (`account`). The reply goes from that mailbox, to
  everyone already on the thread.

## 2. Write the draft

- **Language:** match the chat. When it isn't English, show the owner the English meaning under
  the draft so they know what will be sent.
- **Length:** WhatsApp is 1–3 short lines; email is a few short paragraphs. No filler, no
  "I hope this finds you well".
- **Content:** answer what was asked, with concrete dates and names. Never invent facts, prices,
  dates or promises. Where you don't know, put `[ ? ]` and tell the owner what's missing.
- **Quote-reply:** in a busy WhatsApp group, pass `reply_to_message_id` of the message you're
  answering. For email, it's ignored: the reply always answers the latest message.
- **Files:** attach with `attachments` (files the user gave you) or `attach_media_ids` (files
  already in NetivOS); up to 5 files, 15 MB. Check the reply's file list. If one is missing, it
  didn't arrive, so call again.

Save with `inbox_save_draft_reply` and show the owner the draft: chat, text, English meaning,
files.

## 3. Sending (only when asked)

1. The owner must clearly ask to send this text in this chat.
2. `inbox_send_reply` sends only in chats set to **Read & send**, within the daily and hourly
   limits, and as text only (no files: a draft with files is sent by the owner from NetivOS).
3. It waits in a short undo window. Check `inbox_get_send_status`, then delete the matching draft
   with `inbox_delete_draft` so it can't be sent twice.
4. If the chat is Read only and the owner wants it sent, don't tell them to go change the
   setting: ask with `request_send_access` (short reason, no message content). They approve or
   deny from a push notification. Check `get_send_access_request` before sending. Details in
   `netivos-connector` → "Asking for Read & send".
5. If the reply is `sent: false`, don't retry. Tell the owner the reason; the draft is kept.
6. iPhone SMS can't be replied to from NetivOS. Write the text for the owner to send from their
   phone.

## 3b. A brand-new message (no existing thread)

Use `compose_message` (email or WhatsApp), show the owner the draft, then send with `send_composed`. If the chat setting doesn't allow sending, use `request_send_composed` for the owner's approval. Details: `netivos-connector` → "New messages (compose)".

## 4. Don'ts

- Never add, change or remove email recipients (you can't anyway).
- Never send to a chat the owner didn't name, or "while you're at it".
- Never include verification codes, passwords or account numbers in a reply.
