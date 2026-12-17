# Build notes — deny-retriever (batch24)

- Slug: u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f
- Title: What Cushion? — the retriever denies everything
- Deadline: 2026-12-18T00:01:00Z (Dec 18 07:01 WIB). Entry fee: none
  (entry_fee null, entryFeesUsd 0.00). Pool $2.
- GATE (re-verified from requirements + all-unique description): this is
  a PICTURE bounty, not a text one — "output is one picture: an editorial
  cartoon of a golden retriever planted proudly in the middle of a sofa
  cushion that has well and truly exploded, white fluff everywhere".
  main.py therefore writes ONE file, $OUTPUT_DIR/entry.png (default
  /output, MAKEFUN_OUTPUT_DIR honoured), 1024x1024 PNG, stdlib only,
  asserted PNG magic + <=1 MiB in code. No entry.txt: a text line would
  never be judged here (Lessons 40/41 delivery rule).
- Canonical grievance first (Lesson 44): stuffing everywhere + guilty
  face is the scene every entrant converges on, so ours is the sharpest
  version of that, not a novel scene: crater with torn flaps and burst
  stitching, stuffing banks on arms/rug/lamp/head/nose, torn fabric
  scraps, paw prints in the fluff.
- Counted history + reveal (animal-voice rule, visualised): three cushion
  portraits on the wall, two crossed out in red — the third is the one
  he is sitting in. Last beat is an action: one paw raised, "talk to
  the paw", under the speech bubble "WHAT CUSHION?"
- Drafts discarded: plain dog-on-sofa with fluff (no denial beat);
  cat-blame version (field is full of it, and the brief's dog must carry
  the joke); whistling-dog version (whistle reads as bubbles at judge
  size); courtroom/lawyer version (prop-heavy, cushion stops being the
  story). Kept: side-eye + raised paw + counted portraits.
- Verification: rendered and visually inspected twice (crater widened,
  airborne tufts changed from bubble-like dots to stuffing clouds, text
  de-dotted, side-eye pushed further). Sandbox sim: read-only copy,
  entry.png asserted under the output dir, exit 0. Grep: the only write
  in main.py is entry.png under $OUTPUT_DIR / MAKEFUN_OUTPUT_DIR /
  /output; no repo-local path, no print-only delivery.
- STOP at execution-risk gate: built and pushed, NOT submitted.
