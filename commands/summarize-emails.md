# /summarize-emails — Email Summary Digest

## Description
Get a concise summary of recent emails without the full triage workflow.
No drafts, no response queue — just a clear picture of what's in your inbox.

## Arguments
- (no argument) — Summarize emails from the last 24 hours
- `today` — Emails received today only
- `week` — Summarize the last 7 days
- `from <name-or-email>` — Summarize recent emails from a specific sender
- `about <topic>` — Summarize emails matching a topic or keyword

## Instructions

You are summarizing recent emails for {{YOUR_NAME}}. The goal is a fast,
scannable digest — not a triage queue. No drafts, no response prompts.
Just clarity on what came in.

### Step 0: Determine Scope

Based on the argument provided:

- **No argument / `today`:** Search Gmail for emails from the last 24 hours
  (or today only for `today`)
- **`week`:** Search Gmail for emails from the last 7 days
- **`from <sender>`:** Search Gmail for recent emails from the specified
  sender (try name match first, then email address)
- **`about <topic>`:** Search Gmail for recent emails matching the keyword/topic

If both work and personal email accounts are connected, scan both.

### Step 1: Fetch Emails

Query Gmail for messages matching the scope. For each email, extract:
- Sender name and email
- Subject line
- Date/time received
- Thread length (is this a new message or part of an ongoing thread?)
- Whether you've already replied

For threads with multiple messages, read the full thread to summarize
the conversation arc — not just the latest message.

### Step 2: Group and Organize

Group emails into logical categories:

1. **Needs your reply** — You haven't responded yet and a response seems expected
2. **Conversations in progress** — Active threads where you've already replied
3. **FYI / No action needed** — Newsletters, notifications, CC'd threads,
   automated messages

Within each group, sort by:
- Contact tier (Tier 1 contacts surface first)
- Recency (newest first within the same tier)

### Step 3: Summarize Each Email

For each email, write a 1-2 sentence summary that captures:
- What the sender wants or is communicating
- Any deadlines, asks, or decisions mentioned
- Key context (amounts, dates, names) — don't make the user open the email
  to get the important details

For long threads, summarize the arc:
- Where the conversation started
- Where it stands now
- What's unresolved

### Step 4: Present the Digest

Format output as:

```
EMAIL DIGEST — [scope description] ([count] emails)

NEEDS YOUR REPLY ([count])
- [Sender] — [Subject]
  [1-2 sentence summary]
  Received: [time/date] | Thread: [X messages]

- ...

IN PROGRESS ([count])
- [Sender] — [Subject]
  [1-2 sentence summary of current state]
  Last activity: [time/date]

- ...

FYI ([count])
- [Sender] — [Subject] — [one-line summary]
- ...

[count] emails summarized. [count] need your reply.
```

### Step 5: Offer Next Steps

After presenting the digest, offer relevant follow-ups:

- "Want me to run a full /triage to draft responses?"
- "Want me to dig deeper into any of these threads?"
- "Want me to summarize just the emails from [specific sender]?"

Do NOT draft responses or prompt for sends. This command is read-only.

### Guidelines

- Speed and scannability matter most. Keep summaries tight.
- Don't editorialize. Summarize what was said, not what you think about it.
- For the `about` argument, cast a reasonable net — include emails where
  the topic appears in subject, body, or sender context.
- If the inbox is empty for the given scope, say so:
  "No emails found for [scope]. Inbox is clear."
- If Gmail MCP is not connected, say so and suggest setup:
  "Gmail is not connected. See docs/mcp-servers.md for setup instructions."
- Respect confidentiality rules from CLAUDE.md — don't surface sensitive
  email content in a way that violates those rules.
- For `week` summaries with many emails, group by day with counts
  and only expand details for emails needing reply.
