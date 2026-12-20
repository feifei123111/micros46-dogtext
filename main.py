"""The funniest text a dog would send its owner.

Voice first: lowercase, short bursts, total confidence. The draft
about the couch making the sad noise was cute, but the empty-bowl
emergency below is pure dog logic -- a crisis declared, evidence
checked twice, and a snack debt invented out of thin air and
presented as law. That last clause is the laugh the brief asks for.
"""

import os

MESSAGE = (
    "human. the bowl is empty. i have checked twice. this is not "
    "a drill. also i sat by the door and looked brave, so snacks "
    "are legally owed."
)


def dog_text() -> str:
    text = MESSAGE.strip()
    assert text.startswith("human."), "address the staff properly"
    assert text == text.lower(), "dogs do not capitalise emergencies"
    assert "\n" not in text and len(text) <= 160, "one line, 160 max"
    return text


def main() -> None:
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(dog_text())


if __name__ == "__main__":
    main()
