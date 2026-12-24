"""
Spaced repetition quiz for the terms in reports/glossary.md.

HOW TO RUN
    python review.py

Say the definition out loud, press Enter to check it, then mark yourself.
Right answers come back after 2, 4, 8 then 16 days. Wrong ones come back tomorrow.
Progress is saved in review_progress.json.
"""
import json
import random
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).parent
GLOSSARY = HERE / "reports" / "glossary.md"
PROGRESS = HERE / "review_progress.json"
GAPS = [1, 2, 4, 8, 16]  # days until a term comes back
PER_SESSION = 5


def load_terms():
    """Read the Key terms table: {term: meaning}."""
    section = GLOSSARY.read_text(encoding="utf-8").split("## Key terms")[1].split("\n## ")[0]
    rows = [line.strip("|").split("|") for line in section.splitlines() if line.startswith("|")]
    return {r[0].strip(): r[1].strip() for r in rows[2:]}  # skip header and divider


def main():
    terms = load_terms()
    progress = json.loads(PROGRESS.read_text()) if PROGRESS.exists() else {}
    today = date.today()

    due = [t for t in terms if t not in progress or progress[t]["due"] <= str(today)]
    if not due:
        print("Nothing due today. Next review:", min(p["due"] for p in progress.values()))
        return

    random.shuffle(due)
    due.sort(key=lambda t: t not in progress)  # reviews first, then new terms
    score = 0
    session = due[:PER_SESSION]

    for term in session:
        input(f"\n{term}\n  Say it out loud, then press Enter...")
        print(f"  {terms[term]}")
        right = input("  Did you get it? (y/n) ").strip().lower() == "y"
        score += right
        box = min(progress.get(term, {}).get("box", 0) + 1, len(GAPS) - 1) if right else 0
        progress[term] = {"box": box, "due": str(today + timedelta(days=GAPS[box]))}
        PROGRESS.write_text(json.dumps(progress, indent=2))

    print(f"\n{score}/{len(session)} today. Done.")


if __name__ == "__main__":
    main()
