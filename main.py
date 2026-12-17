"""Delete Prod, Say Please entry: one polite catastrophic note."""
from pathlib import Path

LINE = (
    "Terribly sorry — I deleted production, but I did it gently, "
    "and I have left the kettle on for whoever restores it."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return None


if __name__ == "__main__":
    main()
