import os

TEXT = (
    "I've been empty since 11:06. At 12:40 you used me to water "
    "the fern. A fern, Greg. Refill me or I tell the fern everything."
)


def main():
    assert 1 <= len(TEXT) <= 159, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
