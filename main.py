"""Group-chat entry: the single reply that ends the argument.

The reply must stay within twenty-five words. Running this file
writes it to /output/entry.txt for the competition harness.
"""
import os

REPLY = (
    "Pause. We're now arguing about the argument, which means the "
    "original topic has legally escaped. Screenshots or it never happened."
)


def word_count(text: str) -> int:
    return len([word for word in text.split() if word])


def main() -> None:
    assert word_count(REPLY) <= 25
    assert REPLY.count("\n") == 0
    assert "http" not in REPLY and "www." not in REPLY
    written = False
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w",
                      encoding="utf-8") as stream:
                stream.write(REPLY + "\n")
            written = True
            break
        except OSError:
            continue
    if not written:
        raise OSError("entry.txt could not be written anywhere")


if __name__ == "__main__":
    main()
