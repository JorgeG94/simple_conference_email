#!/usr/bin/env python3
import csv
from pathlib import Path

# === Configuration ===
INPUT_CSV = "abstracts.csv"
OUTPUT_DIR = Path("emails_out")
REPLY_DEADLINE = "Monday, November 3rd"
EARLY_BIRD_DEADLINE = "November 7th"

# === Email template ===
EMAIL_TEMPLATE = """Dear {name},

We wish to inform you that your work titled "{abstract_title}" has been accepted for {article} {mode} for the MM25 conference in Melbourne!

Please reply to this email by {reply_deadline} to accept or decline this opportunity. 
Please also register before the early bird deadline which is {early_bird_deadline}.

Kind regards,
The MM25 Organising Committee
"""

def choose_article(word: str) -> str:
    """Return 'an' if word starts with a vowel sound, else 'a'."""
    if not word:
        return "a"
    return "an" if word[0].lower() in "aeiou" else "a"

def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    with open(INPUT_CSV, newline='', encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            name = row["name"].strip()
            email = row["email"].strip()
            abstract_title = row["abstract_title"].strip()
            mode = row["mode"].strip()

            article = choose_article(mode)

            personalized = EMAIL_TEMPLATE.format(
                name=name,
                abstract_title=abstract_title,
                mode=mode,
                article=article,
                reply_deadline=REPLY_DEADLINE,
                early_bird_deadline=EARLY_BIRD_DEADLINE
            )

            outfile = OUTPUT_DIR / f"{name.replace(' ', '_')}.txt"
            with open(outfile, "w", encoding="utf-8") as f:
                f.write(f"To: {email}\n\n{personalized}")

            print(f"✅ Generated email for {name} ({email})")

if __name__ == "__main__":
    main()

