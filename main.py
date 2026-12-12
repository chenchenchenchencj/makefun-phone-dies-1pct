"""make.fun entry: Phone Dies at 1%, a one-line joke.

The whole job is one funny line about the moment a phone hits 1% and
dies, inside the 140-character gate. This program writes that line to
/output/entry.txt, byte for byte, with no trailing newline. It is a
plain standard-library script: no network, no clock, no randomness.
ENTRY_OUTPUT is a testing hook that redirects the output locally.
Unlike the phone, this program finishes what it starts.
"""

from pathlib import Path

JOKE = (
    "My phone dies at 1% as my Uber arrives. Now I'm making eye "
    "contact with every gray Corolla like we met on Hinge."
)
DEFAULT_TARGET = "/output/entry.txt"
TESTING_OVERRIDE = "ENTRY_OUTPUT"
CHARACTER_GATE = 140


def pick_destination() -> Path:
    """Return where the joke goes: override first, else the default."""
    import os

    chosen = os.environ.get(TESTING_OVERRIDE, DEFAULT_TARGET)
    return Path(chosen)


def render_joke() -> str:
    """Return the joke exactly as entered, one line."""
    return JOKE


def check_gate(line: str) -> None:
    """Stop unless the line is a single ASCII line inside the gate."""
    if not line.isascii() or "\n" in line:
        raise SystemExit("entry must be a single ASCII line")
    if not 1 <= len(line) <= CHARACTER_GATE:
        raise SystemExit("entry is outside the character gate")


def publish_joke() -> Path:
    """Write the joke to disk; return the path written."""
    destination = pick_destination()
    if destination.parent != Path("."):
        destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(render_joke().encode("utf-8"))
    return destination


def confirm_joke(destination: Path) -> None:
    """Read the file back and stop unless it holds exactly the joke."""
    stored = destination.read_bytes()
    wanted = render_joke().encode("utf-8")
    if stored != wanted:
        raise SystemExit("entry file does not match the expected joke")


def main() -> None:
    check_gate(render_joke())
    target = publish_joke()
    confirm_joke(target)


if __name__ == "__main__":
    main()
