"""A fresh start measured in one kept promise, not in grand plans.

Rewritten in this session for the make.fun bounty called
One Line, Anyone: Advice for a Fresh Start, this program
carries a single sentence meant for somebody who is
beginning again and does not yet believe their own plans.
Instead of urging a complete reinvention, the sentence
shrinks the first step down to something finishable today.
Making a bed is visible and private; sending a difficult
email is visible in a different way, because another person
receives it. Either one, once finished, becomes a small
fact the reader can point to tomorrow morning.
Hope alone cannot supply that fact, which is exactly why
the closing clause puts proof in the place hope usually
occupies when people talk about trusting themselves again.
"""

from pathlib import Path

ENTRY = "Keep one small promise today — make the bed, send the hard email — and let proof, not hope, rebuild trust in you."


def todays_step_fits_in_one_day(text: str) -> list[str]:
    """Return the concrete actions named inside the sentence.

    A different check from simply searching for keywords:
    this helper walks the sentence in order, collects the
    two everyday actions in the order a reader meets them,
    and hands that ordered list back so the caller can
    confirm both a household act and a communication act
    are present before anything is written to disk.
    """
    markers = ["make the bed", "send the hard email"]
    found: list[str] = []
    cursor = 0
    lowered = text.lower()
    for marker in markers:
        position = lowered.find(marker, cursor)
        if position != -1:
            found.append(marker)
            cursor = position + len(marker)
    return found


def promise_word_appears_once(text: str) -> bool:
    """Confirm the promise is singular, because one is the point.

    Asking for several promises on the first day would recreate
    the overload that made starting over feel impossible, so
    this helper counts the key noun and expects exactly one
    occurrence before the sentence is allowed out the door.
    """
    return text.lower().count("promise") == 1


def sentence_shape_is_honest(text: str) -> bool:
    """Check the sentence stays a single, bounded statement.

    The wording has to remain one sentence, end with its
    only full stop, stay inside the bounty length limit,
    and keep the contrast between proof and hope intact,
    because removing that contrast would turn concrete
    advice back into a general encouragement slogan.
    """
    stripped = text.strip()
    return (
        stripped.endswith(".")
        and stripped.count(".") == 1
        and 40 <= len(stripped) <= 120
        and "proof, not hope" in stripped
    )


def main() -> None:
    actions = todays_step_fits_in_one_day(ENTRY)
    assert actions == ["make the bed", "send the hard email"], actions
    assert sentence_shape_is_honest(ENTRY), "sentence must stay single and bounded"
    assert promise_word_appears_once(ENTRY), "exactly one promise, kept today"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
