"""Writes the App Store description entry to the output directory."""

import os

TEXT = (
    "Running late? Alibi turns panic into a polished excuse in ten "
    "seconds. Pick a culprit - traffic, weather, a heroic cat, a dying "
    "laptop - set the tone from sheepish to corporate, and get a message "
    "that sounds like you on your most responsible day. One tap copies "
    "it to Slack, email, or text. Alibi remembers every excuse you have "
    "sent, so your boss never hears the same flooded underpass twice, "
    "and a countdown tells you exactly when to hit send. Download "
    "Alibi today and arrive late like a professional."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
