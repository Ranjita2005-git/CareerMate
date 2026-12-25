---
name: careermate
description: >
  A privacy-first career assistant for analyzing job descriptions,
  matching candidate skills, managing professional profiles,
  and generating tailored resumes using the CareerMate MCP server.
---

# CareerMate
## Overview

CareerMate is an open-source, local-first career assistant designed to help candidates prepare for job opportunities.

## Capabilities

- Manage candidate profiles
- Analyze job descriptions
- Match candidate skills with job requirements
- Calculate skill match percentages
- Generate tailored resumes

## Requirements

- Python
- CareerMate MCP server
- An AI agent supporting MCP

The server runs locally on the user's computer.

## Agent Instructions

Use CareerMate when the user wants to:

- Analyze a job description.
- Compare their skills against job requirements.
- Calculate a job match percentage.
- Manage their candidate profile.
- Generate a tailored resume.

## Available MCP Tools

- `analyze_job_description`
- `match_profile_to_job`
- `calculate_match_percentage`
- `generate_resume`
- `init_profile`
- `validate_profile`
- `update_profile`

## Usage Guidelines

1. Check whether the CareerMate MCP server is connected.
2. If it is not connected, guide the user through setup.
3. Use the appropriate MCP tool for the requested task.
4. Never invent candidate skills or experience.
5. Ask for user approval before updating a profile.
6. Keep candidate information private.
7. Do not claim a tool was executed unless it succeeded.