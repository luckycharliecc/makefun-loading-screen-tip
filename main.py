"""Entry program: one loading screen tip for make.fun."""
from pathlib import Path

LINE = (
    "Tip: fold your laundry warm, or the 1.75 kg dog claims the pile "
    "and sleeps in Mili's old coat like she paid rent."
)


def get_line():
    # True household: 1.75 kg Lailaizi wears Mili's old coat,
    # so the warm laundry pile is never unclaimed for long.
    if not 1 <= len(LINE) <= 160:
        raise ValueError("line must be 1-160 characters")
    if len(LINE.split()) > 25:
        raise ValueError("line must be at most 25 words")
    return LINE


def main():
    text = get_line()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
