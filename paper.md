\newpage

# Introduction

This document demonstrates how to use various Markdown and LaTeX features when creating PDF documents with Pandoc.

## Citations

Citations use the syntax `[@citationkey]`. Single citation: [@smith2020]. Multiple citations: [@smith2020; @doe2023; @garcia2021].

In-text citation with author name: @jones2022 demonstrated this technique.

\newpage

# Basic Formatting

## Text Formatting

Regular text, **bold text**, *italic text*, and ***bold italic text***.

Subscript: H~2~O, CO~2~, CH~3~

Superscript: E = mc^2^, x^2^ + y^2^ = z^2^

~~Strikethrough text~~

## Lists

Unordered list:

- First item
- Second item
  - Nested item
  - Another nested item
- Third item

Ordered list:

1. First step
2. Second step
3. Third step

\newpage

# Chemical Formulas (mhchem)

The mhchem package allows typesetting chemical formulas and equations.

## Simple Formulas

Water: $\ce{H2O}$

Sulfuric acid: $\ce{H2SO4}$

Ethanol: $\ce{CH3CH2OH}$

Benzene: $\ce{C6H6}$

Complex molecule: $\ce{Ca(NO3)2}$

## Chemical Equations

Simple reaction: $\ce{2H2 + O2 -> 2H2O}$

Reversible reaction: $\ce{N2 + 3H2 <=> 2NH3}$

With conditions: $\ce{A ->[\text{heat}][\text{catalyst}] B}$

Equilibrium: $\ce{CH3COOH + H2O <=> CH3COO- + H3O+}$

\newpage

# Units and Numbers (siunitx)

The siunitx package provides consistent formatting for numbers and units.

## Temperature

Room temperature: \SI{25}{\celsius}

Freezing point: \SI{0}{\celsius}

Boiling point: \SI{100}{\celsius}

Kelvin: \SI{298.15}{\kelvin}

## Concentrations and Amounts

Molarity: \SI{1.5}{\mole\per\liter}

Mass: \SI{123.45}{\gram}

Volume: \SI{50}{\milli\liter}

Molar mass: \SI{58.44}{\gram\per\mole}

## Numbers with Uncertainty

Measurement with error: \SI{1.234(5)}{\gram}

Temperature: \SI{145.2(3)}{\celsius}

## Scientific Notation

Avogadro's number: \num{6.022e23}

Small value: \num{1.23e-6}

Large value: \num{9.87e12}

## Various Units

Distance: \SI{15}{\meter}

Time: \SI{2.5}{\hour} or \SI{150}{\minute}

Speed: \SI{25}{\meter\per\second}

Energy: \SI{100}{\joule}

Pressure: \SI{1013}{\hecto\pascal}

Concentration: \SI{5.2}{\milli\gram\per\liter}

Parts per million: \SI{15}{\ppm}

\newpage

# Tables

## Basic Table

Simple Markdown table:

| Name  | Value | Unit |
|-------|-------|------|
| Alpha | 1.23  | m    |
| Beta  | 4.56  | kg   |
| Gamma | 7.89  | s    |

## Professional Table (booktabs)

Table with better formatting using booktabs style:

| Parameter | Condition A | Condition B | Condition C |
|-----------|-------------|-------------|-------------|
| Temperature | \SI{25}{\celsius} | \SI{50}{\celsius} | \SI{75}{\celsius} |
| Pressure | \SI{1}{\bar} | \SI{2}{\bar} | \SI{3}{\bar} |
| Time | \SI{1}{\hour} | \SI{2}{\hour} | \SI{3}{\hour} |
| Yield | 85% | 76% | 91% |

: Experimental conditions and results

## Long Table

Tables automatically break across pages when using longtable package:

| Entry | Parameter 1 | Parameter 2 | Parameter 3 | Result |
|-------|-------------|-------------|-------------|--------|
| 1 | 10 | 20 | 30 | 60 |
| 2 | 15 | 25 | 35 | 75 |
| 3 | 20 | 30 | 40 | 90 |
| 4 | 25 | 35 | 45 | 105 |
| 5 | 30 | 40 | 50 | 120 |

: Long table example

\newpage

# Figures

## Single Figure

Include an image from the figs directory:

![Example plot showing data visualization](figs/example_plot.pdf){width=70%}

## Figure Width Control

Small figure (50%):

![Reaction scheme diagram](figs/reaction_scheme.pdf){width=50%}

Medium figure (70%):

![NMR spectrum](figs/nmr_1H.pdf){width=70%}

Large figure (90%):

![Kinetic data](figs/additional_plot.pdf){width=90%}

## Side-by-Side Figures (subcaption)

![First dataset](figs/example_plot.pdf){width=48%}
![Second dataset](figs/additional_plot.pdf){width=48%}

\newpage

# Mathematics

## Inline Math

Inline equations appear in text: $E = mc^2$ and $a^2 + b^2 = c^2$.

Variables: $x$, $y$, $\alpha$, $\beta$, $\Delta$, $\Sigma$

## Display Equations

Centered equation:

$$\Delta G = \Delta H - T\Delta S$$

Multiple equations:

$$F = ma$$

$$PV = nRT$$

## Complex Equations

Quadratic formula:

$$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$

Integration:

$$\int_a^b f(x) \, dx$$

Summation:

$$\sum_{i=1}^{n} x_i = x_1 + x_2 + \cdots + x_n$$

Matrix:

$$\begin{pmatrix}
a & b \\
c & d
\end{pmatrix}$$

Fraction with exponent:

$$k = A e^{-E_a/(RT)}$$

Greek letters and symbols:

$$\alpha + \beta = \gamma \quad \Delta H \quad \nabla \cdot \vec{F} = 0$$

\newpage

# Code Blocks

Inline code: `variable = 42`

Code block with syntax highlighting:
```python
def calculate_area(radius):
    pi = 3.14159
    area = pi * radius ** 2
    return area

result = calculate_area(5)
print(f"Area: {result}")
```

Another language:
```bash
#!/bin/bash
for i in {1..5}; do
    echo "Iteration $i"
done
```

\newpage

# Block Quotes

> This is a blockquote. It can span multiple lines and is useful for highlighting important text or quotations from other sources.
>
> Blockquotes can contain multiple paragraphs.

Nested blockquote:

> First level
>
> > Second level
> >
> > > Third level

\newpage

# Colored Text (xcolor)

Regular text can include \textcolor{red}{red}, \textcolor{blue}{blue}, and \textcolor{green}{green} colors.

Highlighting: \colorbox{yellow}{highlighted text}

\newpage

# Page Breaks

Use `\newpage` to force a page break (as demonstrated throughout this document).

Use `\clearpage` to ensure figures are placed before continuing.

\newpage

# Special Characters

## Symbols

Degree: 25°C

Plus-minus: ±0.5

Arrows: → ← ↔

Math symbols: ≈ ≠ ≤ ≥

## Accents and Diacritics

Café, naïve, résumé

## Non-Breaking Space

Use `~` for non-breaking space: Figure~1, Table~2, Ref.~[@smith2020]

\newpage

# Cross-References

Refer to figures, tables, and equations by mentioning them in text:

See Table 1 for experimental conditions.

Figure 2 shows the results.

As shown in Equation 1, the relationship is linear.

\newpage

# Footnotes

This is a sentence with a footnote.^[This is the footnote text.]

Another sentence with a footnote.^[Footnotes appear at the bottom of the page.]

\newpage

# Links

External link: [Pandoc Documentation](https://pandoc.org)

Internal link to section: See [Introduction](#introduction)

Email: <email@example.com>

URL: <https://example.com>

\newpage

## Quick Reference

**Bold:** `**text**`

**Italic:** `*text*`

**Subscript:** `H~2~O`

**Superscript:** `x^2^`

**Chemical formula:** `$\ce{H2SO4}$`

**Units:** `\SI{25}{\celsius}`

**Math inline:** `$E = mc^2$`

**Math display:** `$$equation$$`

**Citation:** `[@key]`

**Figure:** `![caption](file.pdf){width=70%}`

**Table:** Use Markdown table syntax

**Page break:** `\newpage`

**Code:** `` `code` `` or ` ```language ... ``` `

\newpage

# References

::: {#refs}
:::
