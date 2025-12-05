#!/usr/bin/env python3
"""
Simple Study Session Tracker

Features:
- Start and end study sessions with a subject name.
- Automatically records start time, end time, and duration in minutes.
- Stores data in study_log.json.
- Shows total study time and time per subject.

Run with: python study_tracker.py
"""

import json
import os
from datetime import datetime

LOG_FILE = "study_log.json"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def load_log():
    """Load existing study sessions from JSON file, or return empty list."""
    if not os.path.exists(LOG_FILE):
        return []
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        print("⚠️  Could not read study_log.json, starting with an empty log.")
        return []


def save_log(log):
    """Save study sessions to JSON file."""
    try:
        with open(LOG_FILE, "w", encoding="utf-8") as f:
            json.dump(log, f, indent=2)
    except OSError as e:
        print(f"⚠️  Error saving log: {e}")


def start_session(log):
    """Start a new study session and add it to the log."""
    subject = input("What are you studying? (e.g., Math, Python, Biology): ").strip()
    if not subject:
        print("Subject cannot be empty. Session cancelled.")
        return

    start_time = datetime.now()
    print(f"\n✅ Session started at {start_time.strftime(DATE_FORMAT)}")
    print("Press Enter when you are done studying...")
    input()

    end_time = datetime.now()
    duration_minutes = (end_time - start_time).total_seconds() / 60

    session = {
        "subject": subject,
        "start": start_time.strftime(DATE_FORMAT),
        "end": end_time.strftime(DATE_FORMAT),
        "minutes": round(duration_minutes, 2),
    }

    log.append(session)
    save_log(log)

    print("\n📚 Session saved!")
    print(f"Subject : {subject}")
    print(f"Start   : {session['start']}")
    print(f"End     : {session['end']}")
    print(f"Minutes : {session['minutes']:.2f}\n")


def show_stats(log):
    """Display total study time and per-subject breakdown."""
    if not log:
        print("\nNo study sessions logged yet. Start one from the menu!\n")
        return

    total_minutes = sum(s["minutes"] for s in log)
    sessions_count = len(log)

    # Minutes per subject
    per_subject = {}
    for s in log:
        subj = s["subject"]
        per_subject[subj] = per_subject.get(subj, 0) + s["minutes"]

    print("\n=== Study Stats ===")
    print(f"Total sessions : {sessions_count}")
    print(f"Total minutes  : {total_minutes:.2f}")
    print(f"Total hours    : {total_minutes / 60:.2f}\n")

    print("Time by subject:")
    for subject, minutes in sorted(per_subject.items(), key=lambda x: -x[1]):
        print(f" - {subject}: {minutes:.2f} min ({minutes / 60:.2f} h)")
    print()


def show_menu():
    """Display the main menu and return the chosen option."""
    print("===================================")
    print("      Study Session Tracker")
    print("===================================")
    print("1) Start a new study session")
    print("2) View study stats")
    print("3) Quit")
    choice = input("Choose an option (1-3): ").strip()
    return choice


def main():
    log = load_log()

    while True:
        choice = show_menu()
        if choice == "1":
            start_session(log)
        elif choice == "2":
            show_stats(log)
        elif choice == "3":
            print("Good luck with your studies! 👋")
            break
        else:
            print("Please choose 1, 2, or 3.\n")


if __name__ == "__main__":
    main()
