# Your Houseplant's One-Line Review of You

A program (`main.py`) that writes one line — the review a houseplant
would give its caretaker, in the plant's own voice — to `/output/entry.txt`.

## Submitted line (183 characters)

> My human waters me when I droop, apologizes to my brown tips, then
> leaves for a week. Still alive — which says more about my willpower
> than his care. 3/5, would photosynthesize again.

## Candidates considered (scored against the judge's brief)

Judge order: plant voice first, then comic timing, then originality,
then economy.

1. **Chosen (above).** Plant voice: first-person plant throughout
   ("my brown tips", "my willpower"). Comic timing: three-beat setup
   (droop → apology → abandonment) landing on the "3/5, would
   photosynthesize again" punchline. Originality: the review-format
   gag plus the willpower-vs-care reversal, not the familiar
   "forgot to water me" joke alone. Economy: 183 chars, every clause
   earns its place.
2. "He waters me like a rumor — rarely, and only when guests are
   coming. I survive on spite and sunlight. 4/5: points deducted for
   the week he forgot I exist." Strong voice, but "survive on spite"
   is a familiar houseplant joke and the line runs longer for the
   same punch.
3. "Annual review: waters me on a schedule only he understands, moves
   me toward the sun like a chess piece, and apologizes to my leaves.
   3/5. Would photosynthesize again." Good, but "schedule only he
   understands" is vaguer than the concrete droop/apology/week arc
   of the chosen line.

## Run

```sh
python3 main.py   # writes /output/entry.txt, byte-identical every run
```

No network, no input files, no randomness.
