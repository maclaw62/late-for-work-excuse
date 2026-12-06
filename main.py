"""One Line Only: the late-for-work excuse, delivered in one line."""

import os

EXCUSE = (
    "I was on time, but my alarm clock unionised overnight "
    "and negotiated a later start."
)


def confess_to_the_boss() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    confess_to_the_boss()
