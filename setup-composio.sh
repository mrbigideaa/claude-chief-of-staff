#!/bin/bash

# Composio MCP Setup Script
# This script helps you set up Composio MCP for email integration

set -e

echo "🔧 Composio MCP Setup for Claude Chief of Staff"
echo "================================================"
echo ""

# Check if composio CLI is installed
if ! command -v composio &> /dev/null; then
    echo "📦 Installing Composio CLI..."
    pip install composio-core
else
    echo "✓ Composio CLI is already installed"
fi

echo ""
echo "🔑 Setting up Composio authentication..."
echo "Please visit: https://app.composio.dev/apps"
echo ""
echo "1. Sign up or log in to Composio"
echo "2. Navigate to Settings > API Keys"
echo "3. Generate a new API key"
echo "4. Copy your API key"
echo ""

read -p "Enter your Composio API key: " COMPOSIO_API_KEY

# Save API key
export COMPOSIO_API_KEY="$COMPOSIO_API_KEY"
echo "export COMPOSIO_API_KEY='$COMPOSIO_API_KEY'" >> ~/.bashrc
echo "export COMPOSIO_API_KEY='$COMPOSIO_API_KEY'" >> ~/.zshrc 2>/dev/null || true

echo ""
echo "✓ API key saved to environment"
echo ""

# Initialize Composio
echo "🚀 Initializing Composio..."
composio login

echo ""
echo "📧 Setting up Gmail integration..."
echo ""
echo "Run the following command to connect your Gmail account:"
echo "  composio add gmail"
echo ""
echo "This will open a browser window for OAuth authentication."
echo ""

read -p "Press Enter to connect Gmail now, or Ctrl+C to do it later..."

composio add gmail

echo ""
echo "✅ Composio MCP Setup Complete!"
echo ""
echo "Next steps:"
echo "1. Test the integration: composio apps"
echo "2. Try email summarization: claude"
echo "   Then type: /summarize-emails"
echo ""
echo "📚 Documentation: https://docs.composio.dev"
