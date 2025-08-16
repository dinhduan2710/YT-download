#!/bin/bash
# Script to update yt-dlp to the latest version from GitHub

set -e

echo "🚀 Updating yt-dlp ..."

# Uninstall old version if exists
pip uninstall -y yt-dlp >/dev/null 2>&1 || true

# Install the latest version from GitHub
pip install -U git+https://github.com/yt-dlp/yt-dlp.git

echo ""
echo "✅ yt-dlp has been updated!"
yt-dlp --version
