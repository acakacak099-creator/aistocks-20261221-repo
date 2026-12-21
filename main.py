#!/usr/bin/env python3
"""Write the one-line entry for AI Stocks or Bitcoin: One Line, One Year Out."""
import os

ENTRY = (
    "AI stocks will outperform Bitcoin over the next 12 months: they "
    "collect rent from every firm racing to automate, while Bitcoin's "
    "only cash flow is a more fervent believer."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
