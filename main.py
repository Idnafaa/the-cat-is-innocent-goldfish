"""The Goldfish Moved Itself.

One picture: an orange tabby sitting prim and blameless beside its
water bowl, where a live goldfish now swims, with the empty fishbowl
tipped over next to it. The program copies the shipped PNG to the
output folder as entry.png, byte for byte, on every run.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "cat.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def output_folder():
    """Where the harness wants entry.png; /output unless overridden."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def picture_bytes():
    with open(PICTURE, "rb") as handle:
        data = handle.read()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("cat.png is not a PNG")
    return data


def main():
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.png"), "wb") as handle:
        handle.write(picture_bytes())


if __name__ == "__main__":
    main()
