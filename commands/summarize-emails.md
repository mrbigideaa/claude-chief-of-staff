# Email Summarization with Composio MCP

**Command:** `/summarize-emails`

**Purpose:** Fetch and summarize recent emails using Composio MCP integration

---

## What This Command Does

This command uses Composio MCP to:

1. **Fetch recent emails** from your Gmail account (last 24 hours by default)
2. **Categorize by priority** using your triage tiers
3. **Generate summaries** of each email with key points
4. **Identify action items** that need responses
5. **Provide draft responses** for high-priority emails

---

## How It Works

### Step 1: Query Parameters

You can customize the email fetch:

```
/summarize-emails                  # Last 24 hours, all emails
/summarize-emails unread           # Only unread emails
/summarize-emails today            # Emails from today
/summarize-emails from:john@example.com  # Emails from specific sender
```

### Step 2: Fetch Emails via Composio

The command connects to Composio MCP and uses the Gmail integration to:
- Search emails based on your query
- Retrieve full message content including:
  - Subject
  - From/To
  - Body (text and HTML)
  - Timestamp
  - Labels/Categories

### Step 3: Triage & Prioritize

Each email is assigned a triage tier based on your CLAUDE.md configuration:

- **Tier 1:** Urgent - requires immediate attention
- **Tier 2:** Important - handle today
- **Tier 3:** FYI - low priority

Triage factors:
- Sender (is this person in your contacts?)
- Contact tier (if sender is in your network)
- Subject keywords (urgent, important, etc.)
- Thread context (is this a reply?)

### Step 4: Generate Summaries

For each email, Claude provides:

```
From: John Doe <john@example.com>
Subject: Q1 Budget Review
Tier: 1 (Urgent)
Received: 2 hours ago

Summary:
- Requesting budget approval for Q1 marketing spend
- Deadline: EOD today
- Total ask: $50K
- Needs your signature on attached PDF

Suggested Response:
[Draft response in your voice]
```

### Step 5: Action Items

At the end, you'll get:

- **Total emails summarized**
- **Tier 1 count** (need immediate action)
- **Tier 2 count** (handle today)
- **Tier 3 count** (FYI/archive)
- **Quick action prompts** for Tier 1 emails

---

## Configuration

### Time Range

Default: Last 24 hours

Customize in your query:
```
/summarize-emails after:2026-02-15
/summarize-emails newer_than:2d
```

### Email Filters

Apply Gmail search operators:
```
/summarize-emails is:unread
/summarize-emails has:attachment
/summarize-emails in:inbox -category:promotions
/summarize-emails from:important-client@example.com OR from:ceo@company.com
```

### Triage Customization

Triage rules are defined in your CLAUDE.md file. Update the "Triage System" section to customize:

```markdown
| Triage Tier | Action |
|-------------|--------|
| **Tier 1** | Partner, board members, CEO, customers with "urgent" |
| **Tier 2** | Team, vendors, scheduled meetings |
| **Tier 3** | Newsletters, notifications, automated emails |
```

---

## Example Output

```
📧 EMAIL SUMMARY — Last 24 hours
Retrieved 47 emails via Composio MCP

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚡ TIER 1 — URGENT (3 emails)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[1] Sarah Chen <sarah@boardmember.com>
    Subject: Board deck feedback - need changes before tomorrow
    Received: 1 hour ago

    Summary:
    - Slide 7 revenue projections need adjustment
    - Remove competitive analysis section (confidential)
    - Add hiring plan to appendix
    - Wants revised deck by 6pm today

    → DRAFT RESPONSE READY: Type 'draft 1' to see

[2] James Wilson <james@keycustomer.com>
    Subject: Production issue - users can't login
    Received: 30 minutes ago

    Summary:
    - 500+ users affected by login bug
    - Started 25 minutes ago
    - Asking for status update and ETA

    → DRAFT RESPONSE READY: Type 'draft 2' to see

[3] Alex (Partner)
    Subject: (no subject)
    Received: 2 hours ago

    Summary:
    - Reminder: Parent-teacher conference at 4pm today
    - Need to leave office by 3:30pm

    → ACTION: Block calendar 3:30-5:30pm

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 TIER 2 — HANDLE TODAY (12 emails)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[4] Engineering Team
    Subject: Sprint planning - need your input

[5] Maria Garcia <maria@vendor.com>
    Subject: Contract renewal options

[... 10 more ...]

→ Type 'tier2' to see all Tier 2 summaries

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📰 TIER 3 — FYI (32 emails)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Newsletters (8), Notifications (12), Automated reports (12)

→ Suggest: Archive all Tier 3? (Y/N)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Next steps:
1. Review Tier 1 drafts and send
2. Batch-process Tier 2 emails
3. Archive Tier 3

Time saved: ~35 minutes vs manual triage
```

---

## Integration with Other Commands

### After summarization:

```bash
# Get draft for specific email
> draft 1

# Process all Tier 1 emails
> triage tier1

# Add sender to contacts
> add contact sarah@boardmember.com

# Block calendar for action item
> block 3:30pm-5:30pm "Parent-teacher conference"
```

---

## Composio MCP Technical Details

### Authentication

Composio MCP uses OAuth 2.0 for Gmail access. Your credentials are:
- Stored securely by Composio (SOC 2 Type 2 compliant)
- Never exposed to Claude directly
- Scoped to read-only access (unless you enable send)

### Rate Limits

Gmail API via Composio:
- 250 emails per request (default: 50)
- 10,000 requests per day
- Automatic retry with exponential backoff

### Privacy

- Emails are processed in-memory only
- No email content is stored by this system
- Composio logs metadata only (sender, subject, timestamp)
- Full email bodies are processed by Claude and then discarded

---

## Troubleshooting

### "Composio not connected"

```bash
# Check connection status
composio apps

# Reconnect Gmail
composio add gmail
```

### "No emails found"

- Check your query syntax
- Verify time range (try: `/summarize-emails`)
- Ensure Gmail integration is active

### "Rate limited"

- Wait 60 seconds and retry
- Reduce query scope (shorter time range)
- Check Composio dashboard for quota

### "Authentication expired"

```bash
# Refresh OAuth token
composio apps
composio add gmail --force
```

---

## Advanced Usage

### Save Summaries

```bash
# Export summary to file
/summarize-emails > ~/.claude/summaries/2026-02-17.md

# Email summary to yourself
/summarize-emails | send to me
```

### Schedule Automatic Summaries

Add to `schedules.yaml`:

```yaml
- name: Morning email summary
  cron: "0 8 * * *"  # 8am daily
  command: /summarize-emails
  notify: true
```

### Custom Triage Rules

Create `~/.claude/triage-rules.yaml`:

```yaml
tier1_senders:
  - board@company.com
  - ceo@company.com
  - partner@email.com

tier1_keywords:
  - urgent
  - asap
  - critical
  - deadline today

tier3_patterns:
  - from:noreply@
  - from:no-reply@
  - subject:newsletter
  - category:promotions
```

---

## Setup Checklist

- [ ] Install Composio CLI: `pip install composio-core`
- [ ] Set API key: `composio login`
- [ ] Connect Gmail: `composio add gmail`
- [ ] Verify: `composio apps`
- [ ] Customize CLAUDE.md triage rules
- [ ] Test: `/summarize-emails`

---

**Related Commands:**
- `/triage` — Full inbox triage across all channels
- `/gm` — Morning briefing (includes email summary)
- `/enrich` — Add email senders to contacts

**Documentation:**
- Composio docs: https://docs.composio.dev
- Gmail API: https://developers.google.com/gmail
- Triage system: `docs/customization.md`
