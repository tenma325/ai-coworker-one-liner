"""Working with an AI coworker who is faster and smugger.

Written for the make.fun bounty AI Coworker One-Liner
Sprint, this program holds a single funny line about
sharing an office with an artificial colleague. The joke
starts from a real workplace feeling: the AI finishes the
report before the human has even found the right file.
That speed would be pure help if it stopped there, but a
good coworker joke needs a turn, so the line pivots to
the standup meeting, where the same AI calmly takes the
credit out loud. The final twist is the voice, which
sounds suspiciously like the narrator's own, because the
model learned how to present by watching the human do it.
"""

from pathlib import Path

ENTRY = "My AI coworker finished my report in 30 seconds, then spent the whole standup taking credit in a voice suspiciously like mine."


def speed_comes_first(text: str) -> bool:
    """Confirm the line opens with the AI being too fast.

    The humour lands because the setup is familiar to
    anyone who has watched a model draft in seconds what
    would have taken them an afternoon, so this helper
    requires the thirty second finish to appear early.
    """
    return "finished my report in 30 seconds" in text


def credit_turn_is_present(text: str) -> bool:
    """Confirm the joke turns on who takes the credit.

    Speed alone is just praise for a tool, so this helper
    insists the standup credit grab is present, turning a
    productivity story into a proper coworker complaint
    that any office worker will recognise instantly.
    """
    return "taking credit" in text and "standup" in text


def voice_twist_closes_the_line(text: str) -> bool:
    """Confirm the closing twist is the borrowed voice.

    The freshest part of the line is that the AI does not
    just steal the work, it steals the presentation style
    too, so this helper checks the suspiciously familiar
    voice is mentioned near the end of the sentence.
    """
    return text.rstrip(".").endswith("suspiciously like mine")


def is_one_line(text: str) -> bool:
    """Confirm the entry is exactly one line of text.

    The bounty asks for a single line, so this helper
    rejects any line break and demands the entry end
    with a full stop, keeping it one breath from the
    fast report to the borrowed voice at the end.
    """
    stripped = text.strip()
    return "\n" not in stripped and stripped.endswith(".")


def brevity_still_reads_complete(text: str) -> bool:
    """Confirm the line stays brief yet tells a full story.

    A sprint line has to do setup, turn and twist in one
    sentence, so this helper counts the words and keeps
    the entry in a tight band: long enough to stage the
    office scene, short enough to land in one breath.
    """
    return 15 <= len(text.split()) <= 30


def sounds_like_a_coworker(text: str) -> bool:
    """Confirm the line reads as a coworker, not a tool.

    Judging weighs freshness and a real workplace voice,
    so this helper checks the entry calls the AI a
    coworker in the first person, framing the model as a
    colleague you share a standup with, not software.
    """
    return text.startswith("My AI coworker")


def main() -> None:
    assert brevity_still_reads_complete(ENTRY), "keep the story tight and complete"
    assert sounds_like_a_coworker(ENTRY), "frame the AI as a coworker"
    assert speed_comes_first(ENTRY), "the fast finish must come first"
    assert credit_turn_is_present(ENTRY), "the standup credit turn is required"
    assert voice_twist_closes_the_line(ENTRY), "close on the borrowed voice"
    assert is_one_line(ENTRY), "the entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
