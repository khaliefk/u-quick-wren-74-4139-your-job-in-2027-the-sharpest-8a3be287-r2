"""Your Job in 2027: The Sharpest Line.

Writes one line to /output/entry.txt (fallback: ./entry.txt).
The line must pass the gate: UTF-8 text, 1 to 140 characters,
one sentence, one line, standing alone.

Standard library only. Deterministic: the same FINAL every run.
"""

# Candidate lines, each written for this entry. Every candidate names a
# specific job, pins the twist to a detail from inside that work, and
# lands in a single beat.
CANDIDATES = [
    "By 2027 AI will replace ER triage nurses with vitals alone, since '10 out of 10 pain' while eating chips was never data.",
    "By 2027 AI will replace court reporters, transcribing every cough except the one that meant 'my lawyer told me to say that.'",
    "By 2027 AI will answer 911 in twelve languages, but dispatchers will still hear the silence that means someone is hiding in a closet.",
    "By 2027 AI will chart hospice vitals by the minute, but the nurse will still know the breathing change that means call the daughter now.",
    "By 2027 AI will spot your leak from a photo, then call a plumber for the shutoff valve sealed behind drywall by the last plumber.",
    "By 2027 AI will plan every kindergarten lesson, and teachers will still halve the glue sticks because someone always eats one.",
    "By 2027 AI will sequence the landings, and controllers will keep one edge: sounding calm while saying 'say again' to a panicking pilot.",
    "By 2027 AI will open any smart lock in seconds, so locksmiths will earn their keep drilling deadbolts Grandpa installed backwards.",
    "By 2027 AI will subtitle films instantly, and translators will be hired to stop 'break a leg' from becoming a trip to the hospital.",
    "By 2027 AI will write eulogies from search history, and funeral directors will delete the tabs the family must never hear.",
    "By 2027 AI will grade its own homework, and data annotators will spend their last shift labeling the mistakes it swears it never made.",
]

# Strongest candidate: it names the job, the AI move is a real 2027
# forecast (algorithmic triage on vitals), and the pain-scale detail is
# one only ER staff would reach for. Tightened after the first run:
# "vitals" over "vital signs", "since" over "because", and the filler
# "really" cut, so the punch lands on "never data" with nothing after
# it. One beat, no setup, no padding.
FINAL = CANDIDATES[0]


def gate_problems(text):
    """Return a list of gate failures for text; empty means it passes.

    Gate: 1 to 140 characters, not only white space, one line,
    one sentence.
    """
    problems = []
    if not isinstance(text, str):
        return ["not a string"]
    if not 1 <= len(text) <= 140:
        problems.append("length %d outside 1..140" % len(text))
    if not text.strip():
        problems.append("only white space")
    if "\n" in text or "\r" in text:
        problems.append("more than one line")
    terminators = sum(text.count(mark) for mark in ".!?")
    stripped = text.strip()
    ends_sentence = stripped.endswith((".", "!", "?")) or (
        len(stripped) >= 2
        and stripped[-2] in ".!?"
        and stripped[-1] in "\"'"
    )
    if terminators != 1 or not ends_sentence:
        problems.append("not exactly one sentence")
    return problems


def passes_gate(text):
    return not gate_problems(text)


def write_entry(text):
    """Write text plus a newline to /output/entry.txt.

    Falls back to ./entry.txt when /output cannot be written.
    Returns the path used.
    """
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        return "/output/entry.txt"
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        return "./entry.txt"


def main():
    for index, candidate in enumerate(CANDIDATES, start=1):
        problems = gate_problems(candidate)
        status = "OK" if not problems else "FAIL: " + "; ".join(problems)
        print("candidate %02d (%3d chars) %s" % (index, len(candidate), status))
        if problems:
            raise SystemExit("candidate %d fails the gate" % index)

    problems = gate_problems(FINAL)
    if problems:
        raise SystemExit("FINAL fails the gate: " + "; ".join(problems))

    path = write_entry(FINAL)
    print("FINAL (%d chars): %s" % (len(FINAL), FINAL))
    print("wrote %s" % path)


if __name__ == "__main__":
    main()
