import os

# The pillow's alibi: it only held the head; the snooze button did the lying.
TEXT = (
    "In my defense, I only held your head the way you asked at 11 p.m.; the "
    "snooze button did the lying, I just provided the soft place to believe it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
