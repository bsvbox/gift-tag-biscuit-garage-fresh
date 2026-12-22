from pathlib import Path

ENTRY = "For Dad: ignore the socks. Your real gift is in the garage, wearing a red bow and answering to Biscuit."


def main() -> None:
    assert 1 <= len(ENTRY) <= 120
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
