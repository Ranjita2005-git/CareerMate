
# CareerMate Setup Guide

## 1. Requirements

- Python 3.13 or compatible version
- An AI agent that supports MCP over STDIO
- Git (optional)

## 2. Download CareerMate

Download or clone the CareerMate repository.

Open a terminal inside the CareerMate server directory.

## 3. Create a Virtual Environment

### Windows

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## 5. Configure the MCP Client

Open `mcp-config.json`.

Replace:

- `PATH_TO_PYTHON` with the absolute path to your virtual environment's Python executable.
- `PATH_TO_CAREERMATE/server.py` with the absolute path to the CareerMate server.py file.

Example for Windows:

```json
{
  "mcpServers": {
    "CareerMate": {
      "command": "C:\\path\\to\\CareerMate\\venv\\Scripts\\python.exe",
      "args": [
        "C:\\path\\to\\CareerMate\\server.py"
      ]
    }
  }
}
```

Add this configuration to an MCP-compatible client.

Restart or reconnect the MCP client.

## 6. Verify Installation

Check whether the client detects the CareerMate MCP server.

Verify that the following tools are available:

- analyze_job_description
- match_profile_to_job
- calculate_match_percentage
- generate_resume
- init_profile
- validate_profile
- update_profile

## 7. Local Profile Storage

CareerMate stores candidate profiles locally at:

`~/.careermate/profile.json`

Users can customize this location using the
`CAREERMATE_HOME` environment variable.

## 8. Privacy

- Candidate profiles remain on the user's computer.
- No cloud storage is required by default.
- No telemetry is required by default.
- Users control their own profile data.
