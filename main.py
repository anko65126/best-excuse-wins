from pathlib import Path

EXCUSE = "Sorry, the deploy took the database with it, all 41,000 rows; I restored the backup I called decorative, so it was a rehearsal."


def main():
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(EXCUSE, encoding="utf-8")


main()
