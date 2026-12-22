# CareerMate 🚀

**AI-powered career companion, built with the Model Context Protocol (MCP).**

CareerMate is an open-source, privacy-first MCP server designed to help people manage their professional profiles, analyze job descriptions, match skills, and generate tailored resumes.

The project follows a local-first approach, keeping user profile data on their own machines.

## ✨ Vision

Finding the right job and presenting your skills effectively can be challenging. CareerMate aims to simplify this process through AI-assisted career tools while keeping users in control of their personal information.

## 🎯 Key Goals

- **Profile Management:** Create and validate structured professional profiles.
- **Job Description Analysis:** Understand job requirements and identify important skills.
- **Skill Matching:** Compare candidate profiles against job requirements.
- **Resume Generation:** Generate professional, ATS-friendly, tailored resumes.
- **Privacy First:** Keep personal profile data local by default.
- **Open Source:** Build a tool that developers and job seekers can use and improve together.

## 🛠️ Tech Stack

- **Language:** Python
- **Protocol:** Model Context Protocol (MCP)
- **MCP Architecture:** Tools, Resources, Prompts
- **Data Storage:** JSON, Local File System
- **Python Libraries:** MCP SDK, JSON, OS, pathlib
- **Version Control:** Git and GitHub
- **Development Environment:** Visual Studio Code, Python Virtual Environment

*Additional technologies and dependencies will be introduced as development progresses.*

### MCP Resources and Prompts

CareerMate uses all three core MCP primitives:

**1. Tools**
- Perform operations such as profile updates, skill extraction, job matching, and resume generation.

**2. Resources**
- `profile://candidate` – Exposes the locally stored candidate profile in JSON format through the MCP Resource interface.

**3. Prompts**
- `resume_generation_prompt` – Provides reusable instructions for generating professional, ATS-friendly resumes tailored to a job description.

**Privacy:** Candidate profile data is stored locally on the user's machine. Resume-generation instructions emphasize accuracy and prohibit inventing qualifications or experience.

## 📂 Project Structure

```text
CareerMate/
├── server.py
├── config.py
├── resume_template.md
├── requirements.txt
├── examples/
├── .gitignore
├── LICENSE
└── README.md
```


### Local Profile Storage

CareerMate stores personal profile data outside the repository.

Default location:

```text
~/.careermate/profile.json
```

On Windows:

```text
C:\Users\<username>\.careermate\profile.json
```

You can customize the storage location using the
`CAREERMATE_HOME` environment variable.


## 🚧 Development Status

**Current version: v0.1.0 — In Development**

### Implemented

- [x] MCP server setup
- [x] MCP tool registration
- [x] MCP resources and prompts
- [x] Profile initialization and validation
- [x] Duplicate profile protection
- [x] Local-first profile storage
- [x] Job description skill extraction
- [x] Candidate-job skill matching
- [x] Match percentage calculation
- [x] Tailored Markdown resume generation
- [x] Optional resume sections

### Planned

- [ ] Advanced resume verification
- [ ] Application tracking
- [ ] Automated testing
- [ ] Additional resume templates

## 🔒 Privacy

CareerMate is designed around privacy and local data ownership.

- Personal profile data stays on your local machine by default.
- Personal profile files are excluded from Git tracking.
- No cloud storage or telemetry is planned by default.

Always review generated resumes before sharing them with recruiters.

## Available MCP Tools

### 1. Profile Management
- `init_profile` — Creates a new candidate profile.
- `validate_profile` — Checks whether the profile is valid.
- `update_profile` — Updates an existing profile.

### 2. Job Analysis
- `analyze_job_description` — Extracts skills from a job description.

### 3. Skill Matching
- `calculate_match_percentage` — Calculates the skill match score.
- `match_profile_to_job` — Compares the candidate's skills with job requirements.

### 4. Resume Generation
- `generate_resume` — Generates a tailored Markdown resume based on the job description.


## 🚀 Getting Started

CareerMate is currently under active development. Follow these steps to explore the sample candidate profile.

### Prerequisites

- Python 3.11 or later
- Git
- Visual Studio Code (recommended)

### 1. Clone the repository

```bash
git clone https://github.com/Ranjita2005-git/CareerMate.git
cd CareerMate
```

### 2. Create a virtual environment

**Windows:**

```powershell
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

With the virtual environment activated, run:

```bash
python -m pip install -r requirements.txt
```

This installs the MCP SDK and its required dependencies.

### 4. Local profile storage

CareerMate stores your professional profile locally at:

~/.careermate/profile.json

On Windows, this corresponds to:

C:\Users\<username>\.careermate\profile.json

The storage directory is automatically created when
CareerMate loads its configuration.

You can customize the directory using the
`CAREERMATE_HOME` environment variable.

**Privacy:** Never commit your personal profile to GitHub.

### 5. Start the MCP server

With the virtual environment activated, run:

```bash
python server.py
```

The server runs using the standard input/output (stdio) transport.

It may appear idle while waiting for an MCP client to connect.
This is expected behaviour.

To stop the server manually, press `Ctrl + C`.

## 🤝 Contributing

CareerMate is being developed as an open-source project.
Contributions, ideas, bug reports, and suggestions are welcome. Contribution guidelines will be added as the project matures.

## 📌 Project Philosophy

CareerMate aims to be:
- Open source
- Privacy-first
- Local-first
- Modular and extensible
- Transparent and user-controlled

## 📜 License

CareerMate is licensed under the MIT License.
You are free to use, modify, and distribute this project under the terms of the [MIT License](LICENSE).

Copyright (c) 2026 Ranjita Das.
---
**Built with Python and MCP, for a smarter career journey.** 
