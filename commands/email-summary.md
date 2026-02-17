# /email-summary — Email Summarization (Composio MCP)

## Description
Summarize recent emails using the Composio Gmail MCP server. Get a fast,
structured digest of what landed in your inbox — grouped by importance,
with key takeaways and action items extracted.

## Arguments
- `today` — Summarize emails from the last 24 hours (default)
- `week` — Summarize emails from the last 7 days
- `from <sender>` — Summarize emails from a specific sender
- `about <topic>` — Summarize emails matching a topic/keyword
- (no argument) — Same as `today`

## Prerequisites

Requires the **Composio Gmail MCP server**. See `docs/mcp-servers.md` for setup.

The Composio MCP server provides these Gmail tools:
- `GMAIL_FETCH_EMAILS` — Fetch and filter emails
- `GMAIL_FETCH_MESSAGE_BY_MESSAGE_ID` — Get full message content
- `GMAIL_FETCH_MESSAGE_BY_THREAD_ID` — Get full thread content
- `GMAIL_LIST_THREADS` — List email threads with filtering
- `GMAIL_GET_PROFILE` — Get mailbox profile info

## Instructions

You are running email summarization for {{YOUR_NAME}}. The goal is to produce
a concise, actionable digest — not a raw dump of emails.

### Step 0: Verify MCP Connection

Check that the Composio Gmail MCP server (`gmail-composio`) is available.
If not connected, tell the user:

```
Composio Gmail MCP server not found.

To set it up:
1. Get a Composio API key at https://composio.dev
2. Run: claude mcp add --transport sse gmail-composio https://mcp.composio.dev/partner/composio/gmail/<YOUR_COMPOSIO_API_KEY>
3. Restart Claude Code

See docs/mcp-servers.md for full instructions.
```

### Step 1: Determine Scope

Based on the argument provided:

| Argument | Query |
|----------|-------|
| `today` / (none) | Emails from the last 24 hours |
| `week` | Emails from the last 7 days |
| `from <sender>` | Emails from the specified sender |
| `about <topic>` | Emails matching the topic in subject or body |

Use `GMAIL_FETCH_EMAILS` with appropriate filters. Fetch up to 50 emails
for `today`, up to 100 for `week`.

### Step 2: Classify and Group

Group emails into these categories:

| Category | Criteria |
|----------|----------|
| **Action Required** | Emails that explicitly ask you to do something, contain deadlines, or need a decision |
| **Waiting on You** | Follow-ups, reminders, threads where you haven't replied |
| **FYI / Updates** | Status updates, newsletters, notifications, CC'd threads |
| **Low Priority** | Marketing, automated notifications, mailing lists |

For each email, extract:
- **Sender** and their relationship context (check contact files if available)
- **Subject** / thread topic
- **Key point** — one sentence summarizing what matters
- **Action needed** — if any, be specific

### Step 3: Extract Action Items

Scan across all emails and compile a deduplicated list of action items:
- Things explicitly asked of you
- Deadlines mentioned
- Meetings to confirm or schedule
- Decisions to make
- Follow-ups promised by you

### Step 4: Identify Patterns

For `week` summaries, also surface:
- Who emailed you the most (top 3-5 senders)
- Dominant topics or themes
- Threads that had the most back-and-forth
- Anything that escalated in urgency

### Step 5: Present the Summary

Format output as:

```
EMAIL SUMMARY — [scope: Today / This Week / From: X / About: Y]
[count] emails scanned

ACTION REQUIRED
1. [Sender] — [Subject]
   → [What they need from you] [deadline if any]

2. ...

WAITING ON YOU
3. [Sender] — [Subject]
   → [What's pending: reply, decision, etc.]

FYI / UPDATES
4. [Sender] — [One-line summary]
5. ...

LOW PRIORITY (skippable)
- [count] newsletters, [count] automated notifications
- Notable: [anything worth mentioning]

ACTION ITEMS
□ [Action] — from [Sender]'s email about [topic]
□ [Action] — deadline: [date]
□ [Action]

[For week summaries only:]
PATTERNS
- Top senders: [Name] (X emails), [Name] (Y emails)
- Hot threads: [Subject] (Z messages)
- Themes: [comma-separated list]

Want me to draft replies for any of these, or run a full /triage?
```

### Step 6: Offer Next Steps

After presenting the summary, offer:
- "Want me to draft a reply to any of these?"
- "Want me to run /triage to process these with draft responses?"
- "Want me to add any of the action items to your task list?"

**Remember: Never send any message without explicit approval.**

### Guidelines

- Speed over completeness. A good summary in 30 seconds beats a perfect one in 5 minutes.
- Summarize, don't quote. The user doesn't need email bodies — they need takeaways.
- Be opinionated about priority. If something is clearly low-value, say so.
- Thread awareness: For multi-message threads, summarize the thread state, not each message.
- If a thread involves a known contact (from `~/.claude/contacts/`), note the relationship tier.
- For very long email bodies (newsletters, reports), extract the 2-3 key points only.
- Skip obviously automated emails (no-reply senders, system notifications) unless they contain something unusual.
- If the inbox is empty or has very few emails, say so: "Light inbox — only [X] emails in the last [scope]."
