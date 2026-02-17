# Composio MCP Quick Start

This guide helps you set up Composio MCP for email summarization and other integrations.

---

## What is Composio?

Composio is an integration platform that provides unified API access to 100+ services including Gmail, Google Calendar, Slack, GitHub, and more. It offers MCP-compatible endpoints that Claude can use to interact with these services.

**Key Benefits:**
- ✅ One API key for all integrations
- ✅ SOC 2 Type 2 compliant (enterprise security)
- ✅ Automatic rate limiting and retry logic
- ✅ Advanced email search and filtering
- ✅ Multi-account support

---

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Gmail account
- Composio account (free tier available)

---

## Installation Steps

### 1. Run Setup Script (Recommended)

The easiest way to get started:

```bash
chmod +x setup-composio.sh
./setup-composio.sh
```

This script will:
1. Install the Composio CLI
2. Prompt for your API key
3. Authenticate with Composio
4. Connect your Gmail account

### 2. Manual Setup (Alternative)

If you prefer manual setup:

#### Step 2.1: Install Dependencies

```bash
pip install -r requirements.txt
```

Or install Composio directly:

```bash
pip install composio-core
```

#### Step 2.2: Get API Key

1. Visit https://app.composio.dev/apps
2. Sign up or log in
3. Navigate to **Settings > API Keys**
4. Generate a new API key
5. Copy the key (it starts with `compio_`)

#### Step 2.3: Set Environment Variable

```bash
# Set for current session
export COMPOSIO_API_KEY='your-api-key-here'

# Persist in bash
echo "export COMPOSIO_API_KEY='your-api-key-here'" >> ~/.bashrc
source ~/.bashrc

# Or persist in zsh
echo "export COMPOSIO_API_KEY='your-api-key-here'" >> ~/.zshrc
source ~/.zshrc
```

#### Step 2.4: Authenticate

```bash
composio login
```

#### Step 2.5: Connect Gmail

```bash
composio add gmail
```

This will open a browser window for OAuth authentication. Grant the requested permissions.

---

## Verify Setup

Check that Gmail is connected:

```bash
composio apps
```

You should see:

```
✓ gmail — Connected
  - Status: Active
  - Account: your-email@gmail.com
```

---

## Test Email Summarization

### Option 1: Direct Python Script

```bash
# Summarize last 24 hours
python3 scripts/composio_email_summary.py

# Summarize unread emails
python3 scripts/composio_email_summary.py unread

# Summarize today's emails
python3 scripts/composio_email_summary.py today

# Custom query
python3 scripts/composio_email_summary.py "from:important@example.com"
```

### Option 2: Via Claude

Start Claude Code and use the command:

```bash
claude
```

Then type:

```
/summarize-emails
```

Or with parameters:

```
/summarize-emails unread
/summarize-emails from:boss@company.com
```

---

## Expected Output

You should see something like:

```
📧 Fetching emails via Composio MCP...
✓ Retrieved 47 emails

📊 Triaging and summarizing...

============================================================
📧 EMAIL SUMMARY — 2026-02-17
Retrieved 47 emails via Composio MCP
============================================================

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚡ TIER 1 — URGENT (3 emails)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[1] ⚡ URGENT
From: Sarah Chen <sarah@example.com>
Subject: Board deck feedback - need changes before tomorrow
Received: 2 hours ago

Requesting several changes to the board presentation deck...

---

[... more emails ...]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SUMMARY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Total emails: 47
Tier 1 (urgent): 3
Tier 2 (normal): 12
Tier 3 (low): 32

⚠️  You have urgent emails that need immediate attention!
```

---

## Troubleshooting

### "COMPOSIO_API_KEY not found"

**Problem:** Environment variable not set

**Solution:**
```bash
export COMPOSIO_API_KEY='your-api-key-here'
echo "export COMPOSIO_API_KEY='your-api-key-here'" >> ~/.bashrc
```

### "Gmail not connected"

**Problem:** Gmail integration not authorized

**Solution:**
```bash
# Check connection status
composio apps

# Reconnect if needed
composio add gmail
```

### "Authentication expired"

**Problem:** OAuth token has expired

**Solution:**
```bash
# Force re-authentication
composio add gmail --force
```

### "Rate limited"

**Problem:** Too many API requests

**Solution:**
- Wait 60 seconds and try again
- Reduce query scope (shorter time range)
- Check your Composio dashboard for quota limits

### "No emails found"

**Problem:** Query returned no results

**Solutions:**
- Check your query syntax
- Try a broader time range: `python3 scripts/composio_email_summary.py "newer_than:7d"`
- Verify Gmail is connected: `composio apps`

### Import Error: "No module named 'composio'"

**Problem:** Composio SDK not installed

**Solution:**
```bash
pip install composio-core
```

---

## Gmail Search Query Syntax

Composio uses standard Gmail search syntax. Here are useful examples:

### Time-based Queries

```bash
# Last 24 hours
newer_than:1d

# Last week
newer_than:7d

# After specific date
after:2026/02/15

# Before specific date
before:2026/02/20

# Date range
after:2026/02/15 before:2026/02/20
```

### Sender/Recipient Queries

```bash
# From specific sender
from:john@example.com

# To specific recipient
to:sarah@company.com

# Multiple senders (OR)
from:john@example.com OR from:sarah@company.com
```

### Content Queries

```bash
# Subject contains
subject:meeting

# Subject with quotes (exact phrase)
subject:"quarterly review"

# Body contains
body:proposal

# Has attachment
has:attachment

# Attachment type
filename:pdf
filename:xlsx
```

### Status Queries

```bash
# Unread only
is:unread

# Read only
is:read

# Starred
is:starred

# Important
is:important
```

### Label/Category Queries

```bash
# In inbox
in:inbox

# In specific label
label:work

# Not in promotions
-category:promotions

# Not in social
-category:social
```

### Combined Queries

```bash
# Urgent unread emails from last 24 hours
is:unread newer_than:1d (subject:urgent OR subject:important)

# Work emails with attachments
from:@company.com has:attachment

# Exclude automated emails
-from:noreply -from:no-reply is:unread
```

---

## Advanced Features

### Customize Triage Rules

Edit the `triage_rules` in `scripts/composio_email_summary.py`:

```python
self.triage_rules = {
    "tier1_keywords": ["urgent", "critical", "asap", "deadline"],
    "tier1_senders": ["boss@company.com", "ceo@company.com"],
    "tier3_patterns": ["noreply@", "newsletter", "notification"]
}
```

### Schedule Automatic Summaries

Add to `schedules.yaml`:

```yaml
- name: Morning email summary
  cron: "0 8 * * *"  # 8am daily
  command: python3 scripts/composio_email_summary.py
  notify: true
```

### Export Summaries

```bash
# Save to file
python3 scripts/composio_email_summary.py > ~/summaries/$(date +%Y-%m-%d).txt

# With timestamp
python3 scripts/composio_email_summary.py | tee ~/summaries/email-$(date +%Y-%m-%d-%H%M).txt
```

---

## Additional Integrations

Composio supports 100+ integrations. Here are some useful ones for the Chief of Staff setup:

### Google Calendar

```bash
composio add google-calendar
```

### Slack

```bash
composio add slack
```

### GitHub

```bash
composio add github
```

### Linear (Project Management)

```bash
composio add linear
```

### Notion

```bash
composio add notion
```

View all available integrations:

```bash
composio integrations
```

Or visit: https://docs.composio.dev/integrations

---

## Next Steps

After setup:

1. ✅ Read the full documentation: `commands/summarize-emails.md`
2. ✅ Customize your CLAUDE.md with triage preferences
3. ✅ Set up additional integrations (Calendar, Slack)
4. ✅ Schedule automatic summaries in `schedules.yaml`
5. ✅ Explore advanced query patterns

---

## Resources

- **Composio Docs:** https://docs.composio.dev
- **API Reference:** https://docs.composio.dev/api-reference
- **Integration Catalog:** https://docs.composio.dev/integrations
- **Support:** https://discord.gg/composio

---

## Security & Privacy

### Data Handling

- **Email content** is processed in-memory only
- **No storage** of email bodies (Composio logs metadata only)
- **Claude processes** emails transiently and doesn't persist them
- **OAuth tokens** are encrypted and stored securely by Composio

### Compliance

- **SOC 2 Type 2** compliant
- **GDPR** compliant
- **HIPAA** compliant (Enterprise tier)

### Permissions

Composio Gmail integration requests:
- `gmail.readonly` — Read emails
- `gmail.modify` — Label/organize emails (optional)
- `gmail.send` — Send emails (optional, can be disabled)

You can revoke access anytime at: https://myaccount.google.com/permissions

---

**Questions?** See `docs/mcp-servers.md` or open an issue on GitHub.
