# CareerMate Setup Guide

## 1. Requirements

- Python 3.13 (tested version)
- An AI agent with MCP support
- Git (optional)

## 2. Create a Virtual Environment

Open a terminal in the CareerMate server directory.

### Windows

python -m venv venv
venv\Scripts\Activate.ps1

### macOS / Linux

python3 -m venv venv
source venv/bin/activate

## 3. Install Dependencies

pip install -r requirements.txt

## 4. Start CareerMate

python server.py

## 5. Local Profile Storage

CareerMate stores candidate profiles locally at:

~/.careermate/profile.json

Users can customize this location using the
CAREERMATE_HOME environment variable.

## 6. MCP Configuration

Use mcp-config.json as a reference.

Replace the Python executable and server.py
paths with the absolute paths on your computer.

## 7. Privacy

CareerMate stores candidate profile data locally.
No cloud storage or telemetry is required by default.