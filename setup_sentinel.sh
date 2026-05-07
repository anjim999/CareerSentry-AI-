#!/bin/bash

# Get the absolute path of the current directory
PROJECT_DIR=$(pwd)
PYTHON_PATH=$(which python3)

# Define the cron command
# Runs at 8:15 AM every day (15 mins after the news bot so they don't clash)
CRON_COMMAND="15 8 * * * cd $PROJECT_DIR && $PYTHON_PATH sentinel.py >> $PROJECT_DIR/sentinel.log 2>&1"

# Add to crontab if not already exists
(crontab -l 2>/dev/null | grep -Fv "sentinel.py" ; echo "$CRON_COMMAND") | crontab -

echo "✅ Successfully scheduled the Career Sentinel to run every day at 8:15 AM!"
echo "Logs will be written to: $PROJECT_DIR/sentinel.log"
