# Link navigation test (mdzip-vscode#13)

Open **this file** in MDZip's editor (right-click → Open With → MDZip Editor,
or just open it if MDZip is your default `.md` handler), switch to the
Preview pane, and click each link below. Expected result is noted under each
one — none of this should require editing the file.

[Jump to Section Two](#section-two)

Repeat the whole file with this folder opened two different ways, since
that's exactly what the earlier `localResourceRoots` fix (#12-era) was
about:

1. VS Code → **File > Open Folder...** → this `link-navigation-test` folder.
2. VS Code → **File > Open File...** → just this `main.md`, with no folder open.

## 1. Link to a real sibling file

[Sibling note](./other-note.md)

**Expected:** opens `other-note.md` in MDZip's own preview mode (not a plain
text editor) — mirrors how VS Code's built-in Markdown preview keeps you in
preview as you click through linked docs.

## 2. Link to a folder

[Subfolder](./subfolder/)

**Expected:** reveals/selects `subfolder/` in the Explorer sidebar. (If no
folder is open in the window — case 2 above — there's no Explorer to reveal
it in; VS Code should just do nothing visible rather than error.)

## 3. Link to a non-Markdown file

[JSON data](./data.json)

**Expected:** opens `data.json` in its default editor/viewer — plain text
editor, not forced into MDZip's preview (that forcing only applies to `.md`
targets).

## 4. Link to nothing on disk

[Nowhere](./does-not-exist.md)

**Expected:** nothing happens. No error, no dialog, no navigation.

## 5. Plain external URL — should NOT be touched by this feature

[External site](https://example.com)

**Expected:** whatever normally happens for an external link in the preview
today (opens in your default browser) — this feature must not intercept it.

## 6. Same-page fragment link — should NOT be touched by this feature

[Jump to Section Two](#section-two)

**Expected:** the preview scrolls to the "Section Two" heading below (mdzip-editor#47 —
headings now get GitHub-style anchor ids). Nothing should open or reveal on
disk; this must not reach the workspace-link handling above. The top-of-file
"Jump to Section Two" link should behave identically.

## Section Two

Landing spot for the fragment-link test above.
