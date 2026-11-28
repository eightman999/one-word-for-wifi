import os

WORD = "Gaslighting"


def write_word(output_dir: str) -> None:
    with open(os.path.join(output_dir, "entry.txt"), "w") as f:
        f.write(f"{WORD}\n")


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    write_word(output_dir)


if __name__ == "__main__":
    main()
