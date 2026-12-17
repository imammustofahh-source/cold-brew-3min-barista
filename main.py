import os

ENTRY = (
    "Maya's 3-min-prep barista cold brew: 120g coarse coffee + 720g cold water, "
    "steep 16h, strain, dilute 1:2; secret: pinch of salt kills bitterness, "
    "never squeeze grounds."
)


def main():
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
