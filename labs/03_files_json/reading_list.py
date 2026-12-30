"""A tiny JSON-backed reading list. Run: python reading_list.py"""

import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("reading_list.json")


def load_items():
    if not DATA_FILE.exists():
        return []
    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise RuntimeError(
            f"Could not safely load {DATA_FILE.name}; original file was left unchanged."
        ) from error
    if not isinstance(data, list) or not all(isinstance(item, str) for item in data):
        raise RuntimeError("Saved data must be a JSON list of book-title strings.")
    return data


def save_items(items):
    DATA_FILE.write_text(
        json.dumps(items, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def main():
    try:
        items = load_items()
    except RuntimeError as error:
        print(error)
        return

    while True:
        print("\n1. Show books  2. Add book  3. Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            if not items:
                print("Your reading list is empty.")
            for index, title in enumerate(items, start=1):
                print(f"{index}. {title}")
        elif choice == "2":
            title = input("Book title: ").strip()
            if title:
                items.append(title)
                save_items(items)
                print("Saved.")
            else:
                print("Title cannot be empty.")
        elif choice == "3":
            break
        else:
            print("Choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
