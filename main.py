# A one-line wallet horoscope: the sell target arrives, greed moves it, and rent comes due.
from pathlib import Path

TEXT = "Next week your wallet hits its sell target. You raise it. By Friday you're explaining the roadmap to your landlord."


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
