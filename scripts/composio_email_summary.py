#!/usr/bin/env python3
"""
Email Summarization using Composio MCP
Fetches and summarizes emails from Gmail via Composio integration
"""

import os
import sys
from datetime import datetime, timedelta
from typing import List, Dict, Any
import json

try:
    from composio import Composio, Action
except ImportError:
    print("❌ Composio SDK not installed")
    print("Install with: pip install composio-core")
    sys.exit(1)


class EmailSummarizer:
    """Email summarization using Composio MCP"""

    def __init__(self):
        """Initialize Composio client"""
        api_key = os.environ.get("COMPOSIO_API_KEY")
        if not api_key:
            raise ValueError(
                "COMPOSIO_API_KEY not found. Run setup-composio.sh first."
            )

        self.client = Composio(api_key=api_key)
        self.triage_rules = self._load_triage_rules()

    def _load_triage_rules(self) -> Dict[str, Any]:
        """Load triage rules from configuration"""
        # Default triage rules
        return {
            "tier1_keywords": ["urgent", "asap", "critical", "important", "deadline"],
            "tier1_senders": [],  # Load from contacts if available
            "tier3_patterns": [
                "noreply@",
                "no-reply@",
                "newsletter",
                "notification",
            ],
        }

    def fetch_emails(
        self, query: str = "newer_than:1d", max_results: int = 50
    ) -> List[Dict[str, Any]]:
        """
        Fetch emails from Gmail via Composio

        Args:
            query: Gmail search query (default: last 24 hours)
            max_results: Maximum number of emails to fetch

        Returns:
            List of email dictionaries
        """
        try:
            # Use Composio's Gmail integration to search emails
            action = Action.GMAIL_SEARCH_EMAILS

            result = self.client.execute_action(
                action=action,
                params={"query": query, "max_results": max_results},
            )

            return result.get("data", [])

        except Exception as e:
            print(f"❌ Error fetching emails: {str(e)}")
            return []

    def get_email_details(self, email_id: str) -> Dict[str, Any]:
        """
        Fetch full details for a specific email

        Args:
            email_id: Gmail message ID

        Returns:
            Email details dictionary
        """
        try:
            action = Action.GMAIL_GET_EMAIL

            result = self.client.execute_action(
                action=action, params={"message_id": email_id}
            )

            return result.get("data", {})

        except Exception as e:
            print(f"❌ Error fetching email details: {str(e)}")
            return {}

    def triage_email(self, email: Dict[str, Any]) -> int:
        """
        Assign triage tier to an email

        Args:
            email: Email dictionary

        Returns:
            Triage tier (1=urgent, 2=normal, 3=low priority)
        """
        subject = email.get("subject", "").lower()
        sender = email.get("from", "").lower()
        body = email.get("body", "").lower()

        # Tier 1: Urgent
        for keyword in self.triage_rules["tier1_keywords"]:
            if keyword in subject or keyword in body:
                return 1

        # Tier 3: Low priority
        for pattern in self.triage_rules["tier3_patterns"]:
            if pattern in sender or pattern in subject:
                return 3

        # Default: Tier 2
        return 2

    def format_email_summary(self, email: Dict[str, Any], tier: int) -> str:
        """
        Format a single email summary

        Args:
            email: Email dictionary
            tier: Triage tier

        Returns:
            Formatted summary string
        """
        sender = email.get("from", "Unknown")
        subject = email.get("subject", "(no subject)")
        timestamp = email.get("timestamp", "")
        snippet = email.get("snippet", "")

        # Calculate time ago
        time_ago = self._format_time_ago(timestamp)

        tier_labels = {1: "⚡ URGENT", 2: "📋 NORMAL", 3: "📰 FYI"}
        tier_label = tier_labels.get(tier, "📋 NORMAL")

        summary = f"""
{tier_label}
From: {sender}
Subject: {subject}
Received: {time_ago}

{snippet}

---
"""
        return summary

    def _format_time_ago(self, timestamp: str) -> str:
        """Format timestamp as 'X hours/minutes ago'"""
        try:
            if not timestamp:
                return "Unknown time"

            email_time = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
            now = datetime.now(email_time.tzinfo)
            delta = now - email_time

            if delta.days > 0:
                return f"{delta.days} day{'s' if delta.days > 1 else ''} ago"
            elif delta.seconds >= 3600:
                hours = delta.seconds // 3600
                return f"{hours} hour{'s' if hours > 1 else ''} ago"
            elif delta.seconds >= 60:
                minutes = delta.seconds // 60
                return f"{minutes} minute{'s' if minutes > 1 else ''} ago"
            else:
                return "Just now"

        except Exception:
            return "Unknown time"

    def summarize_emails(self, query: str = "newer_than:1d") -> str:
        """
        Fetch and summarize emails

        Args:
            query: Gmail search query

        Returns:
            Formatted summary string
        """
        print("📧 Fetching emails via Composio MCP...")

        emails = self.fetch_emails(query)

        if not emails:
            return "No emails found matching your query."

        print(f"✓ Retrieved {len(emails)} emails\n")
        print("📊 Triaging and summarizing...\n")

        # Triage emails
        tier1_emails = []
        tier2_emails = []
        tier3_emails = []

        for email in emails:
            tier = self.triage_email(email)
            if tier == 1:
                tier1_emails.append(email)
            elif tier == 2:
                tier2_emails.append(email)
            else:
                tier3_emails.append(email)

        # Build summary
        summary_parts = []

        summary_parts.append("=" * 60)
        summary_parts.append(f"📧 EMAIL SUMMARY — {datetime.now().strftime('%Y-%m-%d')}")
        summary_parts.append(f"Retrieved {len(emails)} emails via Composio MCP")
        summary_parts.append("=" * 60)
        summary_parts.append("")

        # Tier 1: Urgent
        if tier1_emails:
            summary_parts.append("━" * 60)
            summary_parts.append(f"⚡ TIER 1 — URGENT ({len(tier1_emails)} emails)")
            summary_parts.append("━" * 60)
            summary_parts.append("")

            for i, email in enumerate(tier1_emails, 1):
                summary_parts.append(f"[{i}] {self.format_email_summary(email, 1)}")

        # Tier 2: Normal
        if tier2_emails:
            summary_parts.append("━" * 60)
            summary_parts.append(
                f"📋 TIER 2 — HANDLE TODAY ({len(tier2_emails)} emails)"
            )
            summary_parts.append("━" * 60)
            summary_parts.append("")

            for i, email in enumerate(tier2_emails[:5], 1):  # Show first 5
                summary_parts.append(f"[{i}] {self.format_email_summary(email, 2)}")

            if len(tier2_emails) > 5:
                summary_parts.append(
                    f"... and {len(tier2_emails) - 5} more Tier 2 emails"
                )
                summary_parts.append("")

        # Tier 3: FYI
        if tier3_emails:
            summary_parts.append("━" * 60)
            summary_parts.append(f"📰 TIER 3 — FYI ({len(tier3_emails)} emails)")
            summary_parts.append("━" * 60)
            summary_parts.append("")
            summary_parts.append(
                "Newsletters, notifications, and low-priority emails"
            )
            summary_parts.append("")

        # Summary stats
        summary_parts.append("━" * 60)
        summary_parts.append("SUMMARY")
        summary_parts.append("━" * 60)
        summary_parts.append(f"Total emails: {len(emails)}")
        summary_parts.append(f"Tier 1 (urgent): {len(tier1_emails)}")
        summary_parts.append(f"Tier 2 (normal): {len(tier2_emails)}")
        summary_parts.append(f"Tier 3 (low): {len(tier3_emails)}")
        summary_parts.append("")

        if tier1_emails:
            summary_parts.append(
                "⚠️  You have urgent emails that need immediate attention!"
            )

        return "\n".join(summary_parts)


def main():
    """Main entry point"""
    # Parse command line arguments
    query = "newer_than:1d"  # Default: last 24 hours

    if len(sys.argv) > 1:
        # Join all arguments as query
        query = " ".join(sys.argv[1:])

        # Handle shortcuts
        if query == "unread":
            query = "is:unread newer_than:1d"
        elif query == "today":
            query = f"after:{datetime.now().strftime('%Y/%m/%d')}"

    try:
        summarizer = EmailSummarizer()
        summary = summarizer.summarize_emails(query)
        print(summary)

    except ValueError as e:
        print(f"❌ Configuration error: {str(e)}")
        print("\nRun setup-composio.sh to configure Composio MCP.")
        sys.exit(1)

    except Exception as e:
        print(f"❌ Unexpected error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
