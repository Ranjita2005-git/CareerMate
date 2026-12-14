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

- Python
- Model Context Protocol (MCP)
- JSON
- Git and GitHub

*Additional technologies and dependencies will be introduced as development progresses.*

## 📂 Project Structure

```text
CareerMate/
│
├── server.py
├── .gitignore
├── README.md
│
└── profile.json  # Local user data (not committed)
```

The project structure will evolve as new modules, tools, resources, and tests are added.

## 🚧 Development Status

**Current version: Early Development (v0.1.0 – in progress)**

Implemented:
- [x] Initial MCP server setup
- [x] MCP tool registration
- [x] MCP resources
- [x] MCP prompts
- [x] JSON-based profile reading
- [x] Profile initialization
- [x] Profile validation
- [x] Duplicate profile protection

Planned:
- [ ] Job description analysis
- [ ] Candidate-job skill matching
- [ ] Tailored resume generation
- [ ] Resume verification
- [ ] Application tracking
- [ ] Automated testing

## 🔒 Privacy

CareerMate is designed around privacy and local data ownership.

- Personal profile data stays on your local machine by default.
- Personal profile files are excluded from Git tracking.
- No cloud storage or telemetry is planned by default.

Always review generated resumes before sharing them with recruiters.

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

Dependency installation instructions will be finalized as the project structure stabilizes.

### 4. Create your local profile

CareerMate provides a sample profile in:

```text
examples/sample_profile.json
```

Copy it to the project root as your local profile:

**Windows PowerShell:**

```powershell
Copy-Item examples/sample_profile.json profile.json
```

**Linux / macOS:**

```bash
cp examples/sample_profile.json profile.json
```

You can now edit `profile.json` with your own professional information.

**Privacy note:** Your personal `profile.json` is excluded from Git tracking. Never commit your private profile or sensitive information to a public repository.
 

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
This project is intended to be released under the MIT License. The license file will be added separately.
---
**Built with Python and MCP, for a smarter career journey.** 
