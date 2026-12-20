# Merge demo

[`make-merge-demo.py`](make-merge-demo.py) builds `merge-demo/` next to it: a Git repository stopped in the middle of a merge, with every kind of conflict the MDZip merge driver produces. Use it to try a merge view or `mdz merge`.

## Running it

You need Git, Python with Pillow (`pip install pillow`), and the [mdz CLI](https://github.com/mdzip-project/mdzip-cli) 2.2.0 or later. If `mdz` isn't on your PATH, set `MDZ` to its full path.

```sh
python merge/make-merge-demo.py
```

Run it again any time to reset the demo. `merge-demo/` is ignored by this repository's Git.

## What you get

The merge of branch `crew-update` (theirs) into `main` (yours) stops with three conflicted files:

- **`guide.mdz`**, merged by `mdz merge`: conflicts marked in `index.md`, `chapters/systems.md` and `data/supplies.csv`; a file one side deleted and the other edited; a picture both sides replaced; a renamed picture; a manifest title both sides changed; and changes that merge cleanly.
- **`legacy.mdz`**, set to `merge=binary`: a whole-file conflict, to test Keep Yours, Keep Theirs and Compare.
- **`checklist.md`**, a plain Markdown file with two conflicts from Git's own merge (diff3 style).

The script's opening comment lists every case.
