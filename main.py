# A concise one-egg recipe poem with a playful finish. (revised)
from pathlib import Path


def build_entry():
    fragments = [
        "One egg, whisked with ",
        "1 tsp miso and 30ml milk, ",
        "slow-scrambled 4 minutes, ",
        "chives on top: custard ",
        "that thinks it's a main course.",
    ]
    return "".join(fragments)


def main():
    text = build_entry()
    assert 1 <= len(text) <= 180, len(text)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
