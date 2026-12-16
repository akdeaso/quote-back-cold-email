"""Entry: quote-back cold email formula (<=1000 chars, any product)."""

import os
from pathlib import Path

ENTRY = """FILL 8 BLANKS ONCE (60 sec): [Name] [Company] [Quote: their exact 5-8 words from a post, hire or launch] [Pain: cost that quote implies] [Peer: similar company] [Product] [Result: number + time] [Asset: 2-min teardown/checklist/calculator]. Can't quote them? Don't send.

SUBJECTS - pick one, all phone-short:
1. [Company]: "[Quote, first 3 words]..."
2. How [Peer] got [Result]
3. Is [Pain] still open?
4. A 2-min [Asset] for [Name]?

OPENER (2 sentences):
Hi [Name] - saw [Company] say "[Quote]." When that happens, [Pain] usually follows; is it already handled, or still open?

PROOF + ONE CTA:
[Peer] used [Product] and got [Result]. Reply SEND and I will send the [Asset] showing exactly how - no call, no deck, one email.

FOLLOW-UP, day 3 (same thread):
Hi [Name], one bump with something useful: reply SEND for the [Asset], or NO and I will close the loop. Either answer helps.

BREAKUP, day 10:
Should I close your file, [Name]? A one-word NO is fine - I will not chase again."""


REQUIRED_SECTIONS = ("SUBJECTS", "OPENER", "ONE CTA", "FOLLOW-UP", "BREAKUP")
DEFINED_BLANKS = (
    "[Name]", "[Company]", "[Quote", "[Pain", "[Peer", "[Product]",
    "[Result", "[Asset",
)


def validate(entry: str) -> str:
    """Audit the brief literally before writing: length, sections, blanks."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(entry)}")
    for section in REQUIRED_SECTIONS:
        if section not in entry:
            raise ValueError(f"missing required section: {section}")
    for blank in DEFINED_BLANKS:
        if blank not in entry:
            raise ValueError(f"placeholder never defined: {blank}")
    subjects = [line for line in entry.splitlines() if line[:2] in
                ("1.", "2.", "3.", "4.")]
    if len(subjects) != 4:
        raise ValueError(f"expected 4 subject variants, got {len(subjects)}")
    return entry


def main() -> None:
    text = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
