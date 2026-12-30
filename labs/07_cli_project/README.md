# Lab 07 — Command-Line Project Structure

## Objective
Organise a small application into clear modules.

## Suggested structure
```text
task_tool/
├── task_tool/
│   ├── __init__.py
│   ├── __main__.py
│   ├── storage.py
│   └── commands.py
├── tests/
├── README.md
└── requirements.txt
```

## Tasks
1. Separate input/output from business logic.
2. Keep storage operations in a separate module.
3. Provide a `main()` entry point.
4. Validate command arguments and show helpful usage.
5. Add tests for the core logic.

## Deliverable
A small, documented CLI program that can be run locally.
