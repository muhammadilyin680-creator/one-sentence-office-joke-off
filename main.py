"""The One-Sentence Office Joke-Off — make.fun entry.

Writes exactly one sentence (under 200 characters): an original joke
about office life. No network, no secrets, no files outside this
repository.
"""

JOKE = (
    "The printer is the only honest employee here: it jams, "
    "it complains, and it never pretends the meeting could have "
    "been an email."
)

if __name__ == "__main__":
    import os

    assert 1 <= len(JOKE) < 200, f"joke is {len(JOKE)} chars, must be 1-199"
    assert JOKE.strip(), "joke must not be only whitespace"
    # Exactly one sentence: a single terminal period, no other
    # sentence-ending punctuation.
    assert JOKE.strip().endswith("."), "joke must end with a period"
    assert JOKE.count(".") == 1, "joke must contain exactly one period"
    assert "!" not in JOKE and "?" not in JOKE, "joke must have no ! or ?"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)
    print(f"({len(JOKE)} characters, 1 sentence)")
