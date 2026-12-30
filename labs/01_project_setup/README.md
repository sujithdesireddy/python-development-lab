# Lab 01 — Project Setup

## Objective
Create a clean Python project with an isolated environment and dependency record.

## Steps
1. Create a project folder and open it in VS Code.
2. Create a virtual environment: `python -m venv .venv`.
3. Activate it in PowerShell: `\.venv\Scripts\Activate.ps1`. If activation is restricted, run `\.venv\Scripts\python.exe` directly.
4. Check the interpreter: `python --version`.
5. Install a package only when the lab needs it.
6. Save dependencies with `python -m pip freeze > requirements.txt`.
7. Ensure `.venv/`, `.env`, and cache files are ignored by Git.

## Deliverable
A small folder with `main.py`, `README.md`, `.gitignore`, and (if needed) `requirements.txt`.

## Review
Can another person follow the README and reproduce the setup?
