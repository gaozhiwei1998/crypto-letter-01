"""Entry for make.fun competition u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.

Writes one short warm letter to /output/entry.txt (gate: 700 characters).

Why this letter: the first crypto mistake feels like shame, so
the letter starts by naming that feeling instead of lecturing.
Tuition reframes the loss as something bought rather than wasted.
Position sizing is the one lesson worth keeping, because it turns
being wrong from a disaster into a boring event. Writing down the
belief and the outcome stops the memory from rewriting both.
Food, sleep and company come before any chart. Warmth first,
advice second, and no market prediction anywhere.
"""
import os

LINE = "Hey — I know that sick, quiet feeling, because I have stared at the same red number and done the same maths at 2 a.m. You did not ruin anything; you paid tuition, and the lesson is the only part worth keeping: size every bet so being wrong is boring, not life-changing. Write down what you believed, what actually happened, and what you will do next time, then close the app and eat something. The market will still be there tomorrow, and so will you, a little harder to fool. I am proud you told me instead of hiding it. We will look at it together when you are ready."


def write_entry(line, out_dir):
    """Validate the entry text and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry text is empty")
    if len(text) > 700:
        raise ValueError("entry text is over the 700-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
