"""The 2 AM Fridge Excuse — one line, under 15 words, at most 100 chars.

Three candidate drafts, judged against the brief (on-subject excuse,
laugh from the fridge's helplessness or guilt, fresh comic idea,
the fridge's own voice, every word earning its place):

A. "I tried ordering more, but my Wi-Fi said 'touch grass' and disconnected."
   - Nempel brief: smart-fridge feature (ordering/Wi-Fi) doing the excuse.
   - Orisinal: decent — the router as a sassy accomplice is fresh.
   - Berkesan: "touch grass" lands fast, but it is borrowed internet slang
     and the fridge itself stays a bystander, not guilty or helpless.
   - Hemat kata: 12 words; "ordering more" is setup the punchline needs.

B. "Sorry — I let the cheese watch you sleep-eat everything at midnight."
   - Nempel brief: snacks gone, fridge apologising — on subject.
   - Orisinal: sleep-eating witnessed by cheese is a vivid, odd image.
   - Berkesan: strong picture, but the cheese steals the scene and the
     excuse is really "you did it", so the fridge has little voice.
   - Hemat kata: 11 words, though "watch" spends a word on the gag prop.

C. "Don't blame me: 11 PM you ate tomorrow's snacks and swore me to secrecy."
   - Nempel brief: exactly the 2 AM discovery, explained by an earlier raid.
   - Orisinal: "tomorrow's snacks" bends time — tonight's hunger already
     spent tomorrow's stash; the secrecy oath makes the fridge helpless.
   - Berkesan: the accusation flips guilt onto the owner in one beat, and
     the fridge sounds like a put-upon accomplice, not an appliance manual.
   - Hemat kata: 14 words — tight enough, but "Don't blame me" is throat-
     clearing the rest of the line already implies.

Winner: C. It is the only draft where the fridge is both helpless (bound
by the oath) and has attitude, and "tomorrow's snacks" is the freshest
turn. A leans on slang, B on a prop; C's joke survives without either.
"""

import os

# The chosen excuse, tightened from draft C above: "Don't blame me" was
# throat-clearing the accusation already implies, so it goes; "Again."
# earns its word back by making this a repeat offence the fridge has
# clearly endured before. Kept as one constant so the gate checks below
# always measure exactly the bytes that get written.
LINE = "11 PM you ate tomorrow's snacks, then swore me to secrecy. Again."


def check(line: str) -> None:
    """Fail loudly rather than submit a line the gate would refuse."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 100:
        raise ValueError(f"entry is {len(line)} characters; gate allows 100")
    words = line.split()
    if len(words) >= 15:
        raise ValueError(f"entry is {len(words)} words; brief wants under 15")


def main() -> None:
    check(LINE)
    # The grader provides /output; never create, remove, or chmod it.
    # Locally, where /output may not exist, fall back beside the cwd so a
    # test run still shows the exact text that would be judged.
    if os.path.isdir("/output"):
        target = "/output/entry.txt"
    else:
        target = os.path.join(os.getcwd(), "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
