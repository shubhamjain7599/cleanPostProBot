# Telegram Bot Project

## Overview
This is a Telegram bot that cleans and reposts messages to a specified channel. It removes unwanted channel tags and adds a custom tag before posting to your channel.

## Recent Changes
- 2025-11-06: Initial Python 3.12.11 environment setup
- Uploaded Telegram bot project files
- Installed dependencies: Flask 3.0.3 and python-telegram-bot 20.6
- Configured for Replit deployment with keep-alive server

## User Preferences
- Python version: 3.12.11
- Telegram bot with Flask keep-alive server

## Project Architecture
- **main.py**: Bot logic with message handling and Flask keep-alive server
  - Runs Flask server on port 8080 for uptime monitoring
  - Handles text, photo, and video messages
  - Cleans unwanted tags and adds custom channel tag
  - Uses threading to run both Flask and Telegram bot concurrently
- **requirements.txt**: Dependencies (Flask, python-telegram-bot)
- **README.md**: Setup instructions

## Required Secrets
- `TOKEN`: Your Telegram bot token (from @BotFather)
- `CHANNEL_ID`: Your Telegram channel ID (e.g., -1001234567890)

## Features
- Removes specific channel tags from forwarded messages
- Adds custom channel tag (@Stock_Results_News_Express)
- Handles text, photos, and videos
- Flask keep-alive server for 24/7 uptime (UptimeRobot compatible)

## Important: Keeping the Bot Running 24/7

**Free Development Environment (Current Setup):**
- The bot will automatically stop after ~15 minutes of inactivity
- UptimeRobot pings help but don't guarantee 100% uptime
- This is suitable for testing and development

**For True 24/7 Uptime:**
- Deploy using Reserved VM Deployment (starts at $20/month)
- Provides dedicated resources that never stop
- Guaranteed continuous operation

## Next Steps
1. ✅ Secrets configured: TOKEN and CHANNEL_ID
2. ✅ Bot is running in development mode
3. For 24/7 operation: Deploy to Reserved VM (see deployment options)
