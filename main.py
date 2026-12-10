"""AgentQuest entry: writes one growth sentence."""
import os

SENTENCE = (
    "Give every profile a 7-day streak badge that fills one piece per daily "
    "check-in and can only be minted when complete, so users come back daily "
    "to finish it before it resets."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
