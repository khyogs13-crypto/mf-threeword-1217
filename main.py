"""Three-word production outage alert.

Revised after drafting: "Prod Is Down (Dave deployed on Friday)" is the
recycled Friday-deploy meme every entrant will ship. The sharper cut keeps
exactly three words up front, names a person, and lets the parenthetical
escalate: one closed laptop, two million users in the dark. Deadpan, no
explanation, paste-into-team-chat short.
"""

from pathlib import Path

LINE = "Dave Closed Laptop (it was prod; 2,000,000 users just went dark)"


def main() -> None:
    out_dir = Path("/output")
    target = out_dir / "entry.txt" if out_dir.is_dir() else Path("entry.txt")
    target.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
