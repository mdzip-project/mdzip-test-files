# MDZip test files

Real-world files for testing apps and libraries that read or write [MDZip](https://mdzip.org) (`.mdz`) files: everyday documents, formatting and link tests, files written by other apps, imports from other formats, and a few awkward cases.

These aren't the official conformance tests. Those are in [`mdzip-spec/fixtures`](https://github.com/mdzip-project/mdzip-spec/tree/main/fixtures), with expected results for each case. The files here are less formal: use them to see how your app copes with the kinds of files people actually make.

## Using the files

Clone the repository, or download single files from the table below. [`files.json`](files.json) lists every file with its size and SHA-256, for tools that fetch or check them.

- **Read-only files:** Git doesn't keep the read-only flag. After cloning, run [`edge-cases/read-only/make-read-only.ps1`](edge-cases/read-only/make-read-only.ps1) on Windows or [`make-read-only.sh`](edge-cases/read-only/make-read-only.sh) elsewhere.
- **TextBundle samples** are built by [`imports/textbundle/make-textbundles.py`](imports/textbundle/make-textbundles.py), which lists what each one tests.
- **Merge demo:** [`merge/make-merge-demo.py`](merge/make-merge-demo.py) builds a Git repository stopped mid-merge. See [`merge/README.md`](merge/README.md).
- **Large files** are release downloads, not stored in the repository. See [`large/README.md`](large/README.md).

## Files

<!-- files -->
| File | Size | What it tests | Source |
|---|---:|---|---|
| [`formatting/formatting-showcase.md`](formatting/formatting-showcase.md) | 7.7 KB | Every Markdown construct, each with a note on the expected rendering. Includes a deliberately missing image. | Kyle White (MDZip project), CC0 |
| [`formatting/formatting-showcase.mdz`](formatting/formatting-showcase.mdz) | 3.9 KB | The same document packed as an .mdz. | Kyle White (MDZip project), CC0 |
| [`formatting/front-matter.md`](formatting/front-matter.md) | 2.9 KB | YAML front matter at the top of a Markdown file. | Kyle White (MDZip project), CC0 |
| [`formatting/front-matter.mdz`](formatting/front-matter.mdz) | 5.7 KB | The same document in an .mdz, with README.md and AGENTS.md support files. | Kyle White (MDZip project), CC0 |
| [`formatting/markdown-extensions/sample.markdown`](formatting/markdown-extensions/sample.markdown) | 399 bytes | A Markdown file with the extension .markdown, with a picture next to it. Should show like a .md file. The others in this folder use the rest of the extensions PowerToys' Markdown previewer handles. | Kyle White (MDZip project), CC0 |
| [`formatting/markdown-extensions/sample.mdown`](formatting/markdown-extensions/sample.mdown) | 390 bytes | A Markdown file with the extension .mdown, with a picture next to it. Should show like a .md file. | Kyle White (MDZip project), CC0 |
| [`formatting/markdown-extensions/sample.mkdn`](formatting/markdown-extensions/sample.mkdn) | 387 bytes | A Markdown file with the extension .mkdn, with a picture next to it. Should show like a .md file. | Kyle White (MDZip project), CC0 |
| [`formatting/markdown-extensions/sample.mkd`](formatting/markdown-extensions/sample.mkd) | 384 bytes | A Markdown file with the extension .mkd, with a picture next to it. Should show like a .md file. | Kyle White (MDZip project), CC0 |
| [`formatting/markdown-extensions/sample.mdwn`](formatting/markdown-extensions/sample.mdwn) | 387 bytes | A Markdown file with the extension .mdwn, with a picture next to it. Should show like a .md file. | Kyle White (MDZip project), CC0 |
| [`formatting/markdown-extensions/sample.mdtxt`](formatting/markdown-extensions/sample.mdtxt) | 390 bytes | A Markdown file with the extension .mdtxt, with a picture next to it. Should show like a .md file. | Kyle White (MDZip project), CC0 |
| [`formatting/markdown-extensions/sample.mdtext`](formatting/markdown-extensions/sample.mdtext) | 393 bytes | A Markdown file with the extension .mdtext, with a picture next to it. Should show like a .md file. | Kyle White (MDZip project), CC0 |
| [`formatting/markdown-extensions/loaf.png`](formatting/markdown-extensions/loaf.png) | 4.8 KB | Picture shown by every sample in this folder. | Kyle White (MDZip project), CC0 |
| [`formatting/math/math-showcase.md`](formatting/math/math-showcase.md) | 4.5 KB | LaTeX math, one case at a time, each with what to expect: $…$, $$…$$ and math blocks, layouts, symbols, formulas in headings, lists and tables, prices and variables that must stay text, a formula wider than the page, mistakes, and formulas that try to add a link or picture or run forever. | Kyle White (MDZip project), CC0 |
| [`formatting/math/math-showcase.mdz`](formatting/math/math-showcase.mdz) | 2.8 KB | The same document packed as an .mdz. | Kyle White (MDZip project), CC0 |
| [`links/link-navigation-test/main.md`](links/link-navigation-test/main.md) | 2.3 KB | Links to a heading, another note, a JSON file and a folder, from loose .md files. Open main.md and follow the steps. | Kyle White (MDZip project), CC0 |
| [`links/link-navigation-test/other-note.md`](links/link-navigation-test/other-note.md) | 195 bytes | Link target for main.md. | Kyle White (MDZip project), CC0 |
| [`links/link-navigation-test/data.json`](links/link-navigation-test/data.json) | 173 bytes | JSON link target for main.md. | Kyle White (MDZip project), CC0 |
| [`links/link-navigation-test/subfolder/placeholder.txt`](links/link-navigation-test/subfolder/placeholder.txt) | 37 bytes | Folder link target for main.md. | Kyle White (MDZip project), CC0 |
| [`links/svg-links-test.mdz`](links/svg-links-test.mdz) | 866.5 KB | Links inside SVG images, an SVG with script (must not run), and a 1.2 MB draw.io SVG. | Kyle White (MDZip project), CC0 |
| [`links/web-images/web-images.md`](links/web-images/web-images.md) | 3.5 KB | Images on the web, for testing an app's offer to download them into the file: 8 offered and 1 status badge; 4 download (Markdown, repeated, HTML, reference-style SVG, linked behind a redirect) and 4 fail (404, not an image, http, localhost). Each case says what to expect. Needs an internet connection. | Kyle White (MDZip project), CC0 |
| [`links/web-images/web-images.mdz`](links/web-images/web-images.mdz) | 2.0 KB | The same document packed as an .mdz, for Download Web Images. | Kyle White (MDZip project), CC0 |
| [`everyday/agile-story.mdz`](everyday/agile-story.mdz) | 3.8 KB | A fill-in template: task lists, hard line breaks, AGENTS.md. | Kyle White (MDZip project), CC0 |
| [`everyday/developer-guide.mdz`](everyday/developer-guide.mdz) | 15.3 KB | A long real document with code blocks, tables and a logo image. | Kyle White (MDZip project), CC0 |
| [`everyday/pendulum-lab.mdz`](everyday/pendulum-lab.mdz) | 2.7 KB | A short lab report with math: formulas in the text, a table and a list, an SVG picture, prices in dollars, and a link to a second document with the derivation. | Kyle White (MDZip project), CC0 |
| [`everyday/my-archive.mdz`](everyday/my-archive.mdz) | 7.8 KB | draw.io diagrams (.drawio and .drawio.svg), an empty folder entry and a file name with a space. | Kyle White (MDZip project), CC0 |
| [`everyday/pasted-image.mdz`](everyday/pasted-image.mdz) | 13.5 KB | A document with one pasted screenshot, as made by converting a .md file to .mdz. | Kyle White (MDZip project), CC0; the screenshot shows app icons owned by their makers |
| [`everyday/trip-plan.mdz`](everyday/trip-plan.mdz) | 5.1 KB | Two linked documents and an SVG image. | Kyle White (MDZip project), CC0 |
| [`everyday/letter/Letter.mdz`](everyday/letter/Letter.mdz) | 99.6 KB | A letter with a styles/ folder (reference.docx, CSS, letterhead picture) for printing and Word export. | Kyle White (MDZip project), CC0 |
| [`everyday/letter/Letter - Studio print.pdf`](everyday/letter/Letter%20-%20Studio%20print.pdf) | 124.3 KB | Letter.mdz printed from MDZip Studio, for comparison. | Kyle White (MDZip project), CC0 |
| [`everyday/letter/Letter - Word export.pdf`](everyday/letter/Letter%20-%20Word%20export.pdf) | 116.1 KB | Letter.mdz exported to Word and saved as PDF, for comparison. | Kyle White (MDZip project), CC0 |
| [`everyday/letter/letterhead.docx`](everyday/letter/letterhead.docx) | 54.8 KB | The Pandoc reference document with the letterhead, built by make_template.py. | Kyle White (MDZip project), CC0 |
| [`everyday/letter/letterhead.png`](everyday/letter/letterhead.png) | 45.1 KB | The letterhead picture. | Kyle White (MDZip project), CC0 |
| [`everyday/letter/make_template.py`](everyday/letter/make_template.py) | 7.1 KB | Builds letterhead.docx. | Kyle White (MDZip project), CC0 |
| [`exports/google-voice-alex-rivera.mdz`](exports/google-voice-alex-rivera.mdz) | 62.8 KB | Output of the Google Voice Chat Exporter: HTML layout, avatars and photos. Made-up person and pictures. | Kyle White (MDZip project), CC0 |
| [`merge/make-merge-demo.py`](merge/make-merge-demo.py) | 13.9 KB | Builds a Git repository stopped mid-merge, with every kind of .mdz merge conflict. See merge/README.md. | Kyle White (MDZip project), CC0 |
| [`edge-cases/read-only/ro_btn.mdz`](edge-cases/read-only/ro_btn.mdz) | 148 bytes | Read-only copy of savetest.mdz. Saving must not silently fail or overwrite it; the app should say it is read-only or offer Save As. Run the script in this folder after cloning to make it read-only. | Kyle White (MDZip project), CC0 |
| [`edge-cases/read-only/ro_saveas.mdz`](edge-cases/read-only/ro_saveas.mdz) | 148 bytes | Read-only copy of savetest.mdz. Saving must not silently fail or overwrite it; the app should say it is read-only or offer Save As. Run the script in this folder after cloning to make it read-only. | Kyle White (MDZip project), CC0 |
| [`edge-cases/read-only/ro_title.mdz`](edge-cases/read-only/ro_title.mdz) | 148 bytes | Read-only copy of savetest.mdz. Saving must not silently fail or overwrite it; the app should say it is read-only or offer Save As. Run the script in this folder after cloning to make it read-only. | Kyle White (MDZip project), CC0 |
| [`edge-cases/read-only/savetest.mdz`](edge-cases/read-only/savetest.mdz) | 148 bytes | A one-file archive with no manifest, writable, for comparison with the read-only copies. Its heading is escaped (\# Hi there), so it shows as text. | Kyle White (MDZip project), CC0 |
| [`imports/wflixu/test-rust.mdz`](imports/wflixu/test-rust.mdz) | 642 bytes | An .mdz in the wflixu/mdz format (a different format with the same extension). | Kyle White (MDZip project), CC0 |
| [`imports/textbundle/Weekend Bread.textbundle`](imports/textbundle/Weekend%20Bread.textbundle) | 5.5 KB | TextBundle: a plain note with headings, lists, a quote, a link and one image. | Kyle White (MDZip project), CC0 |
| [`imports/textbundle/Weekend Bread.textpack`](imports/textbundle/Weekend%20Bread.textpack) | 5.4 KB | The same note as a TextPack (zipped TextBundle). | Kyle White (MDZip project), CC0 |
| [`imports/textbundle/Bear Features.textbundle`](imports/textbundle/Bear%20Features.textbundle) | 996 bytes | TextBundle using Bear's own Markdown: #tags (nested and multi-word), ==highlights==, to-dos, [[wiki links]], a table, a footnote and a hard line break. No images. | Kyle White (MDZip project), CC0 |
| [`imports/textbundle/Bear Features.textpack`](imports/textbundle/Bear%20Features.textpack) | 949 bytes | The same note as a TextPack. | Kyle White (MDZip project), CC0 |
| [`imports/textbundle/Garden Plan.textbundle`](imports/textbundle/Garden%20Plan.textbundle) | 44.7 KB | TextBundle with awkward file names (spaces, brackets, an accent, an en dash, an emoji), a PDF and a CSV attachment, links written with angle brackets and in %-encoded form, and a link to a missing image that should be reported. | Kyle White (MDZip project), CC0 |
| [`imports/textbundle/Garden Plan.textpack`](imports/textbundle/Garden%20Plan.textpack) | 24.9 KB | The same note as a TextPack. | Kyle White (MDZip project), CC0 |
| [`imports/textbundle/Odd Names.textpack`](imports/textbundle/Odd%20Names.textpack) | 5.1 KB | TextPack only: picture names with ? and :, which Windows can't use for files. Converting must rename them and update the links. | Kyle White (MDZip project), CC0 |
| [`imports/epub/joseph-conrad_short-fiction.epub`](imports/epub/joseph-conrad_short-fiction.epub) | 1.5 MB | EPUB import: a large, well-formed EPUB 3 book. | Standard Ebooks (standardebooks.org), CC0; texts public domain in the US |
| [`apps/solomd/fileinfoentry.mdz`](apps/solomd/fileinfoentry.mdz) | 20.2 KB | An archive written by SoloMD, with 9 pasted images. | Kyle White (MDZip project), CC0; the images are logos and icons owned by their makers |
| [`apps/solomd/export-note.mdz`](apps/solomd/export-note.mdz) | 6.1 KB | A note exported by SoloMD with an image. | Kyle White (MDZip project), CC0; the image is the Obsidian logo |
| [`apps/solomd/keep-on-save.mdz`](apps/solomd/keep-on-save.mdz) | 2.0 KB | The mdzip-spec keep-on-save sample after an edit and save in SoloMD. | Kyle White (MDZip project), CC0 |
<!-- /files -->

## License

Everything here is released under [CC0 1.0](LICENSE): copy, change and reuse the files in your own tests with no conditions. These parts are exceptions:

- **Icons in three files:** the pictures in [`apps/solomd/fileinfoentry.mdz`](apps/solomd/fileinfoentry.mdz), [`apps/solomd/export-note.mdz`](apps/solomd/export-note.mdz) and [`everyday/pasted-image.mdz`](everyday/pasted-image.mdz) are screenshots of logos and app icons (Windows, Visual Studio Code, macOS Finder, Microsoft Teams, Obsidian and others). They belong to their owners and aren't covered by CC0. The text in those files is.
- **Public-domain books:** the texts in [`imports/epub/joseph-conrad_short-fiction.epub`](imports/epub/joseph-conrad_short-fiction.epub) and the `books.mdz` download are public domain in the United States. Some may still be under copyright in other countries; check your local law before using them there.

Apart from the MDZip project's own names, the people and businesses in these files are made up.

## Adding files

Add only files you made yourself or that are public domain or CC0, with no personal details. Then list the file in [`files.json`](files.json) and run:

```sh
python tools/update.py
```

It fills in sizes and hashes, checks that every file is listed, and rebuilds the tables in this README.
