import os
import sys

LINE = 'Udah makan belum? Jangan bilang "nanti", Ibu tau kamu pasti telat makan lagi.'


def main() -> None:
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError:
        sys.stdout.write(LINE)


if __name__ == "__main__":
    main()
