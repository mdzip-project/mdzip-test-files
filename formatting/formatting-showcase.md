---
title: Formatting showcase
description: One example of every Markdown construct MDZip renderers should handle, for visual and fixture testing.
tags: [test, fixture, formatting]
---

# Formatting showcase

Each section shows one kind of formatting. A note under each heading describes
the **expected rendering** so the output can be checked by eye or turned into
assertions. Sections marked *(extension)* are GFM or renderer extensions, not
CommonMark core.

---

## 1. Headings

# Heading level 1
## Heading level 2
### Heading level 3
#### Heading level 4
##### Heading level 5
###### Heading level 6

Setext heading level 1
======================

Setext heading level 2
----------------------

> Expected: six ATX levels getting smaller, then two Setext headings matching H1 and H2.

## 2. Inline emphasis

Plain text, *italic with asterisks*, _italic with underscores_,
**bold with asterisks**, __bold with underscores__,
***bold italic***, **bold with *nested italic* inside**,
~~strikethrough~~ *(extension)*, and `inline code`.

Mid-word: un*frigging*believable, but snake_case_words_stay_plain.

Code containing backticks: `` `backtick` `` and ``` `` double `` ```.

## 3. Paragraphs and line breaks

This is the first paragraph. It wraps across
several source lines but should render
as one paragraph with no breaks.

This line ends with two trailing spaces  
so this line starts on a new line (hard break).

This line ends with a backslash\
so this line also starts on a new line.

This is a separate paragraph after a blank line.

## 4. Unordered lists

- Item one
- Item two
  - Nested 2.1
  - Nested 2.2
    - Deep 2.2.1
    - Deep 2.2.2
      - Deeper 2.2.2.1
- Item three

* Asterisk marker
* Asterisk marker

+ Plus marker
+ Plus marker

> Expected: each level indented further than its parent, with markers changing per level (disc, circle, square). The three marker styles above render as three separate lists.

## 5. Ordered lists

1. First
2. Second
   1. Second-one
   2. Second-two
      1. Deep one
3. Third

Starts at a number other than 1:

7. Seven
8. Eight
9. Nine

Every number written as 1:

1. One
1. Two
1. Three

> Expected: nested ordered lists indent per level, the second list starts at 7, and the third counts 1, 2, 3.

## 6. Mixed and loose lists

1. Ordered parent
   - Bullet child
   - Bullet child
     1. Ordered grandchild
     2. Ordered grandchild
2. Ordered parent

- Loose list item one (blank lines between items).

- Loose list item two, with a second paragraph:

  This paragraph belongs to item two and should be indented with it.

- Loose list item three, containing a code block:

  ```js
  console.log("inside a list item");
  ```

- List item containing a quote:

  > Quoted text inside a list item.

## 7. Task lists *(extension)*

- [x] Completed task
- [ ] Open task
- [ ] Parent task
  - [x] Completed subtask
  - [ ] Open subtask

## 8. Blockquotes

> A single-level blockquote with **bold** and `code`.
>
> A second paragraph in the same quote.

> Level one
> > Level two
> > > Level three

> #### Heading inside a quote
>
> - List inside a quote
> - Second item
>
> ```text
> Code inside a quote
> ```

## 9. Code

Fenced, with a language:

```typescript
interface Entry {
  path: string;
  size: number;
}

export function total(entries: Entry[]): number {
  return entries.reduce((sum, e) => sum + e.size, 0);
}
```

Fenced, no language:

```
plain fenced block
    indentation is preserved
```

Tilde fence:

~~~python
def greet(name: str) -> str:
    return f"Hello, {name}"
~~~

Indented code block (four spaces):

    $ mdz pack ./docs -o docs.mdz
    $ mdz validate docs.mdz

A long line that should scroll horizontally, not wrap:

```text
0123456789 0123456789 0123456789 0123456789 0123456789 0123456789 0123456789 0123456789 0123456789 0123456789 0123456789
```

## 10. Tables *(extension)*

| Left aligned | Centered | Right aligned |
|:-------------|:--------:|--------------:|
| apple        |    1     |          1.00 |
| banana       |    22    |         22.50 |
| cherry       |   333    |        333.75 |

Table with inline formatting and an escaped pipe:

| Syntax        | Example                  | Notes                    |
|---------------|--------------------------|--------------------------|
| Bold          | **bold**                 | Inline formatting works  |
| Code          | `a \| b`                 | Escaped pipe in code     |
| Link          | [MDZip](https://mdzip.org) | Links work in cells    |
| Empty cell    |                          |                          |

## 11. Links

- Inline link: [MDZip.org](https://mdzip.org)
- Inline link with title: [MDZip.org](https://mdzip.org "The MDZip home page")
- Reference link: [the specification][spec]
- Collapsed reference: [MDZip][]
- Autolink: <https://mdzip.org>
- Bare URL *(extension)*: https://mdzip.org
- Email autolink: <info@mdzip.org>
- Relative link to a sibling document: [front-matter.md](front-matter.md)
- Link to a heading in this document: [Jump to tables](#10-tables-extension)

[spec]: https://mdzip.org/specification.html "MDZip specification"
[MDZip]: https://mdzip.org

## 12. Images

Inline SVG data URI (always available, no external file needed):

![A grey square](data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20width%3D%2264%22%20height%3D%2264%22%3E%3Crect%20width%3D%2264%22%20height%3D%2264%22%20fill%3D%22%23888%22%2F%3E%3C%2Fsvg%3E "Grey square")

Missing image (should show alt text or a broken-image placeholder):

![Alt text for a missing image](images/does-not-exist.png)

Image as a link:

[![Linked grey circle](data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20width%3D%2232%22%20height%3D%2232%22%3E%3Ccircle%20cx%3D%2216%22%20cy%3D%2216%22%20r%3D%2216%22%20fill%3D%22%23555%22%2F%3E%3C%2Fsvg%3E)](https://mdzip.org)

## 13. Horizontal rules

Three styles, each should render as a rule:

***

---

___

## 14. Footnotes *(extension)*

Here is a statement with a footnote.[^1] And another one.[^note]

[^1]: The first footnote.
[^note]: A named footnote with **formatting** and a [link](https://mdzip.org).

## 15. Inline HTML

Press <kbd>Ctrl</kbd> + <kbd>S</kbd> to save.

H<sub>2</sub>O and E = mc<sup>2</sup>.

<mark>Highlighted with a mark element.</mark>

<details>
<summary>Click to expand</summary>

Hidden content with **Markdown** inside the details block.

</details>

<div align="center">Centered via an HTML div.</div>

## 16. Escapes and special characters

\*not italic\*, \_not italic\_, \`not code\`, \# not a heading, \[not a link\](url)

HTML entities: &copy; &amp; &lt;tag&gt; &mdash; &nbsp;(nbsp) &#x2603;

Unicode: café, naïve, 日本語, Ελληνικά, عربي, emoji 🎉 ✅ 📦

A literal less-than: 1 < 2, and an ampersand: R&D.

## 17. Mermaid diagram *(extension)*

```mermaid
flowchart LR
  A[Markdown + images] --> B{mdz pack}
  B --> C[(document.mdz)]
  C --> D[Studio]
  C --> E[VS Code]
```

```mermaid
sequenceDiagram
  participant U as User
  participant S as Studio
  U->>S: Open document.mdz
  S-->>U: Render preview
```

## 18. Math *(extension, may render as plain text)*

Inline: $E = mc^2$

Block:

$$
\sum_{i=1}^{n} i = \frac{n(n+1)}{2}
$$

## 19. Edge cases

A very long word that must wrap or overflow cleanly:
Pneumonoultramicroscopicsilicovolcanoconiosis_Pneumonoultramicroscopicsilicovolcanoconiosis_Pneumonoultramicroscopicsilicovolcanoconiosis

An empty list item:

-
- Item after an empty item

A list right after a paragraph with no blank line:
- Should still be a list (CommonMark)
- Second item

### Heading with closing hashes ###

### Heading with `code` and **bold** and a [link](https://mdzip.org)

The end.
