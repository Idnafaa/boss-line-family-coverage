"""One line to your boss you'd never send.

The typed-it, stared-at-it, deleted-it reply to every
"we're a family here" speech that ends in a denied leave form.
"""

import os

LINE = (
    "You keep calling us a family, but my real family doesn't make me "
    "file a form three weeks ahead to attend my sister's wedding, "
    'then deny it for "coverage."'
)


def output_dir():
    """Where the grader wants entry.txt: env override, else /output."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main():
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
