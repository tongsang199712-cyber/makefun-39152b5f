"""A smoke detector leaves a one-star restaurant review."""

from pathlib import Path

LINE = (
    "One star: the chicken arrived so blackened I reported arson, "
    "sang the alarm solo, and the chef still asked if I wanted it medium-rare."
)
MAX_CHARS = 180


def main() -> None:
    assert LINE.strip() == LINE, "line must not have surrounding whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, over {MAX_CHARS}"

    output_dir = Path("/output") if Path("/output").exists() else Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"{LINE} ({len(LINE)}/{MAX_CHARS} chars)")


if __name__ == "__main__":
    main()
