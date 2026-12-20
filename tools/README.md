# sdoc2gaphor: requirements from StrictDoc to Gaphor

StrictDoc is the master for your requirements: IDs, titles, statements and parent links.
`sdoc2gaphor.py` copies them into your Gaphor model, so you never type a requirement twice.
The sync goes one way only, from StrictDoc to Gaphor.

| In StrictDoc | In Gaphor |
|---|---|
| UID | Id of the requirement |
| TITLE (or the UID if there is no title) | name |
| STATEMENT | text |
| Parent link | «deriveReqt» from the child to the parent requirement |

RATIONALE and VERIFICATION stay in StrictDoc: SysML requirements in Gaphor have no fields for them.
Test cases (TEST_CASE, from Practical 5 on) stay in StrictDoc too: the tool skips them.

## What it does

1. **Check** runs `strictdoc export` (which also validates your documents), reads the model and lists:
   - **ADD**: requirement IDs that are not in the model yet. They go into the package you choose
     (default: the one with "Requirements" in its name), in the model tree only, not on a diagram.
   - **TEXT / NAME**: requirements whose text or name in the model differs from StrictDoc.
     They are overwritten. Line breaks and extra spaces do not count as a difference.
   - **DERIVE**: Parent links without a matching «deriveReqt» in the model.
   - **WARNING**: requirements or «deriveReqt» links that exist only in the model, the same ID
     used twice, requirements without an ID. The tool never deletes anything. Fix these by hand.
2. **Apply Changes** carries out the listed actions. It first re-reads both sides. If anything has
   changed since the check, it shows a new check instead of writing.

Every run is appended to `sdoc2gaphor.log` next to the model. Before writing, the model is copied to
`sdoc2gaphor_backups/`, which keeps the last 10 copies.

## Use it

Run it with the Python of your StrictDoc virtual environment. Nothing else needs to be installed.

    source .venv/bin/activate          # Windows: .venv\Scripts\activate
    python sdoc2gaphor.py              # opens the window

1. Choose the StrictDoc folder (`docs`) and the model (`.gaphor`), then press **Check**.
2. Read the list. Fix warnings in StrictDoc or Gaphor if needed, then press **Check** again.
3. **Close the model in Gaphor**, then press **Apply Changes**. If Gaphor still has the model open,
   it overwrites the changes the next time it saves.
4. Open the model in Gaphor. The new requirements are in the model tree. Drag them onto your
   diagrams and draw the «satisfy» and «verify» links there: those belong to Gaphor.

Only the model keeper runs the tool and commits the `.gaphor` file, as in Practical 2. Add these
two lines to `.gitignore`:

    sdoc2gaphor.log
    sdoc2gaphor_backups/

Command line, e.g. for a CI job:

    python sdoc2gaphor.py docs model.gaphor            # check only; exit code 2 = changes pending
    python sdoc2gaphor.py docs model.gaphor --apply    # check and apply
    python sdoc2gaphor.py docs model.gaphor --package "02 Requirements"

If the window does not open ("No module named tkinter"): on macOS with Homebrew Python, run
`brew install python-tk`; on Debian/Ubuntu, run `sudo apt install python3-tk`. Or use the command line.

## For maintainers

- Needs Python 3.9 or later. It uses only the standard library and calls StrictDoc through its
  JSON export.
- The tool writes the `.gaphor` XML directly, in Gaphor's own layout: one tag per line,
  properties in alphabetical order. Reading and writing an unchanged model gives a byte-identical
  file. Line endings (LF/CRLF) are kept.
- New requirements get `externalId`, `name`, `text`, `package` and `owningPackage`. The package
  gets both `ownedType` and `packagedElement` entries.
- A «deriveReqt» stores `sourceContext` = the parent (arrow head) and `targetContext` = the child.
  The child requirement owns the link (`targetDirectedRelationshipPropertyPath_`), which is what
  Gaphor does when you draw one.
- Model file format version 4 only (Gaphor 3.x). Other versions are refused.
- Tests: `python -m pytest tests` (needs StrictDoc and pytest).
- 2026-12-14: TEST_CASE nodes are skipped (17 pytest tests pass; checked against the BTMS model).
- Tested 2026-12-07 with StrictDoc 0.31.0 and Gaphor 3.3.2 on macOS:
  - 16 pytest tests pass;
  - the four AEB course models round-trip byte-identically;
  - Gaphor's own loader (`gaphor exec`) reads synced models correctly, and re-saving them in
    Gaphor gives byte-identical files.
- The GUI was tested on macOS only.
