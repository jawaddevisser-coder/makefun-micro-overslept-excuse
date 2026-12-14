# Check

Competition: `u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7`
(The Funniest Excuse You Overslept With, $2, top 5 paid).

Gate: `/output/entry.txt` must be UTF-8 text of 1-120 characters,
not only white space.

The line is 113 characters plus one trailing newline:

> My 6 a.m. alarm rang, but in my dream I'd worked all day and been laid off, so I collected my severance in sleep.

Verified grader-style before handoff:

- Copy of the repo made read-only under `/tmp`, run as user `nobody`
  with cwd `/` and `MAKEFUN_OUTPUT_DIR` pointing at a fresh folder.
- Two runs, both exit 0, outputs byte-identical.
- Character count checked at 113 (<= 120), single line, UTF-8.

`main.py` is Python standard library only. It tries
`$MAKEFUN_OUTPUT_DIR/entry.txt`, then `/output/entry.txt`, then
`entry.txt` beside the script, swallowing `OSError` at each step.
It never deletes or clears `/output`.
