---
title: Math showcase
description: LaTeX math in Markdown, one case at a time, each with what to expect.
tags: [test, math, formatting]
---

# Math showcase

LaTeX formulas in Markdown, written the way GitHub takes them. Each section says what to **expect**. An app without math support shows the source, dollar signs and all.

## 1. In a sentence

*Expect: each formula sits on the text's baseline, in the text's color.*

The roots of $ax^2 + bx + c = 0$ are $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$, for $a, b, c \in \mathbb{R}$ and $a \neq 0$.

With backticks inside the dollar signs, for formulas Markdown might misread: $`a_1 * b_1 * c_1`$.

Punctuation can follow directly: $x$, $y$; ($z$).

## 2. On its own line

*Expect: centered, with larger sums and fractions.*

On one line:

$$\int_{-\infty}^{\infty} e^{-x^2}\,dx = \sqrt{\pi}$$

Across lines:

$$
\sum_{n=1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6}
$$

In a `math` code block:

```math
\lim_{n \to \infty} \left( 1 + \frac{1}{n} \right)^{n} = e
```

With a number at the right:

$$E = mc^2 \tag{1}$$

## 3. Layouts

*Expect: the equals signs line up, the matrix has tall parentheses, and the cases have one large brace.*

Aligned steps:

$$
\begin{aligned}
(x + y)^2 &= (x + y)(x + y) \\
          &= x^2 + xy + yx + y^2 \\
          &= x^2 + 2xy + y^2
\end{aligned}
$$

A matrix:

$$
\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1}
= \frac{1}{ad - bc} \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}
$$

Cases:

$$
|x| = \begin{cases} x & \text{if } x \ge 0 \\ -x & \text{if } x < 0 \end{cases}
$$

A table with lines:

$$
\begin{array}{c|c|c}
p & q & p \land q \\ \hline
T & T & T \\
T & F & F \\
F & T & F
\end{array}
$$

## 4. Letters and symbols

*Expect: every symbol is drawn, none as an empty box or a plain letter.*

- Greek: $\alpha, \beta, \gamma, \theta, \lambda, \pi, \omega, \Gamma, \Delta, \Omega$
- Number sets: $\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R} \subset \mathbb{C}$
- Styles: $\mathbf{v}$, $\mathcal{L}$, $\mathfrak{g}$, $\mathrm{d}x$, $\mathsf{A}$, $\mathtt{x}$
- Accents: $\hat{x}, \bar{x}, \vec{v}, \dot{q}, \ddot{q}, \widetilde{abc}, \overline{AB}$
- Relations: $\leq, \geq, \approx, \equiv, \propto, \in, \notin, \subseteq, \perp, \parallel$
- Arrows: $\to, \mapsto, \Rightarrow, \iff, \xrightarrow{\text{heat}}$
- Marks: $\boxed{x = 1}$, $\cancel{x}$, $\underbrace{a + b + c}_{\text{three terms}}$
- Color: $\textcolor{red}{a} + \textcolor{green}{b}$

## 5. Beside other Markdown

*Expect: both the Markdown and the formulas work.*

### The formula $e^{i\pi} + 1 = 0$ in a heading

**Bold text with $x^2$**, *italic text with $y^2$*, and [a link with $z^2$](#1-in-a-sentence).

The underscores and stars here aren't emphasis: $a_1 * b_1$ and $a_2 * b_2$.

1. A list item with $\frac{1}{2}$
2. And one with a formula of its own:

   $$a^2 + b^2 = c^2$$

> A quote with $\sqrt{2} \approx 1.414$.

| Shape | Area | At $r = 2$ |
|---|:---:|---:|
| Circle | $\pi r^2$ | $12.57$ |
| Sphere | $4 \pi r^2$ | $50.27$ |

A footnote can have one too.[^gauss]

[^gauss]: Such as $\sum_{k=1}^{n} k = \frac{n(n+1)}{2}$.

## 6. Dollar signs that aren't math

*Expect: this section looks exactly as typed, with no formulas.*

- Coffee is $5 and lunch is $12.
- It costs US$15, or $1,000 for a hundred.
- The variables $HOME and $PATH, or $HOME/$USER.
- In code: `$x$` and `echo $HOME $PATH`.
- Escaped: \$x\$.

```sh
total=$((price + tax)); echo "$total $$"
```

## 7. A formula wider than the page

*Expect: the formula scrolls sideways by itself. The page doesn't.*

$$1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10 + 11 + 12 + 13 + 14 + 15 + 16 + 17 + 18 + 19 + 20 + 21 + 22 + 23 + 24 + 25 + 26 + 27 + 28 + 29 + 30 + 31 + 32 + 33 + 34 + 35 + 36 + 37 + 38 + 39 + 40 = 820$$

## 8. Mistakes

*Expect: each mistake shows its source or a short error, and the text after it is unharmed.*

An unknown command, $\notacommand{x}$, in a sentence.

An unfinished fraction:

$$
\frac{a}{b
$$

A stray $$ in a sentence takes nothing with it.

This paragraph is ordinary text.

## 9. Things a formula must not do

*Expect: no link, no picture, no request to example.com, no freeze, and the page still doesn't scroll sideways.*

- No link: $\href{https://example.com/}{\text{click me}}$
- No picture: $\includegraphics{https://example.com/pixel.png}$
- No endless loop: $\def\a{\a\a}\a$
- No giant: $\rule{100000em}{1em}$

The end. If you can read this, section 9 did no harm.
