# MCP Server Setup

MCP (Model Context Protocol) servers give Claude access to external services
like Gmail, Google Calendar, Slack, and more. The more servers you connect,
the more powerful your AI Chief of Staff becomes.

---

## Required Servers

These two servers are the minimum for a useful experience.

### Gmail

Enables: Email triage, drafting, sending, searching

**Installation:**

```bash
# Using the Gmail MCP server
npx @anthropic-ai/claude-code mcp add gmail
```

Follow the OAuth flow to authorize access to your Gmail account.

**Configuration:**

The Gmail MCP server is configured in your Claude Code MCP settings. The exact
location depends on your installation, but is typically at:

```
~/.claude/mcp_settings.json
```

**Multiple accounts:**

If you have separate work and personal Gmail accounts, you can add them as
separate MCP servers:

```bash
npx @anthropic-ai/claude-code mcp add gmail         # Work account
npx @anthropic-ai/claude-code mcp add gmail-personal # Personal account
```

Update your CLAUDE.md to reference both servers:
```markdown
| Gmail (work) | Connected | Work email triage |
| Gmail (personal) | Connected | Personal email triage |
```

**Verify it works:**

```
> Search my email for messages from today
```

---

### Google Calendar

Enables: Scheduling, availability checks, meeting prep, calendar creation

**Installation:**

```bash
npx @anthropic-ai/claude-code mcp add google-calendar
```

Follow the OAuth flow to authorize calendar access.

**Verify it works:**

```
> What's on my calendar today?
> Am I free next Tuesday at 2pm?
```

---

## Recommended Servers

These significantly enhance the experience but aren't strictly required.

### Slack

Enables: Slack DM triage, channel monitoring, message drafting

**Installation:**

```bash
npx @anthropic-ai/claude-code mcp add slack
```

You'll need a Slack app token with appropriate scopes (channels:history,
im:history, search:read, chat:write, users:read).

**Verify it works:**

```
> Show me my recent Slack DMs
> Search Slack for messages about "product launch"
```

---

## Optional Servers

Add these based on your workflow.

### WhatsApp

Enables: WhatsApp message triage, contact search, messaging

**Note:** WhatsApp MCP requires a bridge service. Setup varies by implementation.

```bash
npx @anthropic-ai/claude-code mcp add whatsapp
```

**Verify it works:**

```
> Show my recent WhatsApp messages
```

---

### iMessage (macOS Only)

Enables: iMessage triage, reading messages

**Note:** Only works on macOS. Requires accessibility permissions.

```bash
npx @anthropic-ai/claude-code mcp add imessage
```

**Verify it works:**

```
> Show my recent iMessages
```

---

### Granola

Enables: Meeting notes search and retrieval

Granola records and summarizes your meetings. The MCP server lets Claude
search and retrieve those notes.

```bash
npx @anthropic-ai/claude-code mcp add granola
```

**Verify it works:**

```
> Search my meeting notes for "product roadmap"
```

---

### PostHog

Enables: Product analytics queries, dashboard access

Useful for product leaders who want Claude to pull metrics during conversations.

```bash
npx @anthropic-ai/claude-code mcp add posthog
```

**Verify it works:**

```
> What's our weekly active users trend?
```

---

### Linear

Enables: Issue tracking, project management, engineering workflow

Useful for engineering leaders managing sprints and backlogs.

```bash
npx @anthropic-ai/claude-code mcp add linear
```

**Verify it works:**

```
> Show my assigned Linear issues
```

---

## Alternative: Composio Gmail MCP

[Composio](https://composio.dev) provides a hosted MCP server for Gmail (and 850+ other
SaaS apps). It handles OAuth, token refresh, and scoping automatically. This is a good
option if you want a managed Gmail integration or plan to connect additional services
through a single provider.

### Why use Composio?

- **Managed auth** — Composio handles OAuth flows, token refresh, and scopes
- **Broader toolkit** — Access 40+ Gmail actions (fetch, send, draft, label, thread, contacts)
- **Multi-app** — Same provider for Gmail, Google Calendar, Slack, and hundreds more
- **SOC 2 Type 2 compliant** — Encrypted at rest and in transit

### Setup

**1. Get a Composio API key:**

Sign up at [composio.dev](https://composio.dev) and get your API key from the dashboard.

**2. Add the MCP server to Claude Code:**

```bash
claude mcp add --transport sse gmail-composio https://mcp.composio.dev/partner/composio/gmail/<YOUR_COMPOSIO_API_KEY>
```

This registers an SSE-based MCP server named `gmail-composio` with Claude Code.

**3. Restart Claude Code** for the changes to take effect.

**4. Verify the setup:**

```bash
# In Claude Code, check MCP servers:
/mcp

# Test with a query:
> Summarize my emails from today
```

### Available Gmail Actions (Composio)

| Action | Description |
|--------|-------------|
| `GMAIL_FETCH_EMAILS` | Fetch emails with filtering, pagination, and full content |
| `GMAIL_SEND_EMAIL` | Send an email |
| `GMAIL_CREATE_EMAIL_DRAFT` | Create a draft with to/cc/bcc, attachments, threading |
| `GMAIL_REPLY_TO_THREAD` | Reply within a thread |
| `GMAIL_LIST_THREADS` | List threads with filtering and pagination |
| `GMAIL_FETCH_MESSAGE_BY_THREAD_ID` | Get all messages in a thread |
| `GMAIL_LIST_LABELS` | List all labels |
| `GMAIL_MODIFY_EMAIL_LABELS` | Add/remove labels from messages |
| `GMAIL_GET_PROFILE` | Get mailbox profile info |
| `GMAIL_GET_CONTACTS` | Fetch contacts from the account |
| `GMAIL_SEARCH_PEOPLE` | Search contacts by name, email, phone |

See the [full action list](https://docs.composio.dev/toolkits/gmail) for all 40+ available actions.

### Using with /email-summary

Once connected, use the `/email-summary` command for fast email digests:

```
/email-summary              # Summarize today's emails
/email-summary week         # Summarize this week
/email-summary from Jane    # Emails from a specific sender
/email-summary about launch # Emails about a topic
```

### Composio vs. Standard Gmail MCP

| | Standard Gmail MCP | Composio Gmail MCP |
|---|---|---|
| **Setup** | `claude mcp add gmail` | `claude mcp add --transport sse gmail-composio <URL>` |
| **Auth** | Local OAuth flow | Composio-managed OAuth |
| **Actions** | Standard Gmail API | 40+ specialized actions |
| **Other apps** | Gmail only | 850+ SaaS apps via same provider |
| **Cost** | Free | Free tier available, paid for higher usage |
| **Privacy** | Direct to Google | Routed through Composio |

Both work with all existing commands (`/triage`, `/gm`, etc.). Choose based on your
preference for self-hosted vs. managed infrastructure.

---

## Adding Custom MCP Servers

Claude Code supports any MCP-compatible server. If you use a service that has
an MCP server available, you can add it:

```bash
# Generic pattern
npx @anthropic-ai/claude-code mcp add <server-name>

# Or configure manually in mcp_settings.json
```

After adding a server, update your CLAUDE.md's "MCP Servers" section so Claude
knows it's available.

---

## Troubleshooting

### "MCP server not found"

Make sure the server is installed:
```bash
npx @anthropic-ai/claude-code mcp list
```

### "Authentication failed"

Re-authenticate:
```bash
npx @anthropic-ai/claude-code mcp remove gmail
npx @anthropic-ai/claude-code mcp add gmail
```

### "Rate limited"

MCP servers may rate-limit requests. If you see rate limit errors:
- Reduce automation frequency in `schedules.yaml`
- Use `quick` mode for triage instead of full scans
- Batch queries when possible

### Server-specific issues

Each MCP server may have its own setup requirements (API keys, OAuth scopes,
permissions). Check the server's documentation for specific troubleshooting.

---

## What to Connect First

If you're just getting started, connect servers in this order:

1. **Gmail** — Unlocks email triage (biggest productivity win)
2. **Google Calendar** — Unlocks scheduling intelligence
3. **Slack** — Unlocks Slack triage (if your team uses Slack)
4. **Everything else** — Add as needed based on your workflow

You can always add more servers later. The system degrades gracefully —
if a server isn't connected, Claude simply skips that channel during triage.
