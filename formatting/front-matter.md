---
title: Understanding Front Matter
description: What YAML front matter is, how it works, and where it is used.
author: Kyle White
date: 2026-09-09
tags: [markdown, front-matter, metadata, yaml]
draft: false
---

# Understanding Front Matter

**Front matter** is a block of metadata placed at the very top of a Markdown
file, fenced by lines of three hyphens (`---`). The content above this line —
the `title`, `date`, `tags`, and so on — is the front matter for this very
document.

## Basic syntax

```markdown
---
title: My Post
date: 2026-09-09
tags: [markdown, meta]
draft: false
---

# Body content starts here
```

Rules of thumb:

- It must be the **first thing** in the file. No blank lines, no BOM, nothing
  above the opening `---`.
- The block is closed by a matching `---` on its own line.
- Everything after the closing fence is normal Markdown.

## What goes inside

The body of the fence is almost always **YAML**, so you get:

| Type        | Example                              |
|-------------|--------------------------------------|
| String      | `title: Hello World`                 |
| Number      | `weight: 10`                         |
| Boolean     | `draft: false`                       |
| List (flow) | `tags: [a, b, c]`                    |
| List (block)| `tags:`<br>`  - a`<br>`  - b`         |
| Nested map  | `author:`<br>`  name: Kyle`<br>`  email: k@example.com` |

## Format variants

| Fence         | Language | Seen in                    |
|---------------|----------|----------------------------|
| `---` … `---` | YAML     | Jekyll, Hugo, Eleventy, Obsidian, most tools |
| `+++` … `+++` | TOML     | Hugo                       |
| `---` … `...` | YAML     | Pandoc (also accepts `---`)|
| `{ … }`       | JSON     | Hugo, some custom pipelines|

## Where it is used

Front matter is **not** part of the CommonMark spec. It is a convention that
spread from Jekyll and is now handled by:

- Static site generators — Hugo, Eleventy, Gatsby, Astro, Next.js
- Note tools — Obsidian, Foam, Dendron
- Document processors — Pandoc

## Common fields

There is no universal schema, but these names recur:

- `title` — display title, distinct from the filename
- `date` / `lastmod` — publication and update timestamps
- `description` / `summary` — used for `<meta>` tags and list previews
- `tags` / `categories` — taxonomy
- `slug` / `permalink` — URL override
- `draft` — exclude from production builds
- `layout` / `template` — which template renders the page

## Gotchas

- A stray space or tab before the opening `---` makes most parsers treat it as
  a horizontal rule instead, silently ignoring the metadata.
- Colons inside unquoted string values break YAML: use
  `title: "Notes: part one"`, not `title: Notes: part one`.
- Tabs are invalid for YAML indentation — use spaces.
- Dates are parsed as real timestamps in YAML; quote them if you want a plain
  string.
