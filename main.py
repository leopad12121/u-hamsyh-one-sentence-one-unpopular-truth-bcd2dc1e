"""Emit the competition entry line to a file and to standard output.

The entry sentence lives in ENTRY. Before anything is written, the
sentence is checked against the competition's shape rules: it has to be
plain UTF-8 text, between one and two hundred characters long, a single
line, and it cannot be empty or made only of spaces. If any of those
checks fails the program stops with an error instead of producing a
bad file.

The destination folder comes from the MAKEFUN_OUTPUT_DIR environment
variable and falls back to /output when that variable is not set.
"""

import os

ENTRY = "Nobody misses you at work after two weeks — they miss the admin password only you knew."

DEFAULT_DIR = "/output"
LOWER_BOUND = 1
UPPER_BOUND = 200


def _check_sentence(sentence):
    if not isinstance(sentence, str):
        raise ValueError("entry must be a string")
    if sentence.strip() == "":
        raise ValueError("entry must contain visible text, not only spaces")
    # A line of pure punctuation has no claim in it, so it cannot carry an
    # "unpopular truth" — reject it rather than letting it pass as a sentence.
    if not any(char.isalnum() for char in sentence):
        raise ValueError("entry must contain at least one letter or digit")
    if len(sentence) < LOWER_BOUND or len(sentence) > UPPER_BOUND:
        raise ValueError("entry length must be within 1 to 200 characters")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must fit on exactly one line")
    sentence.encode("utf-8")


def _write_entry(sentence, folder):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(sentence + "\n")
    return path


def main():
    _check_sentence(ENTRY)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_DIR)
    _write_entry(ENTRY, folder)
    print(ENTRY)


if __name__ == "__main__":
    main()
