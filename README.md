# Measure Theory

A course in measure theory, integration and measure-theoretic probability,
written to be read alongside three textbooks:

- **Axler**, *Measure, Integration & Real Analysis* — clean, complete proofs
  and a careful order of results (open access);
- **Tao**, *An Introduction to Measure Theory* — Lebesgue measure built step
  by step from boxes and Jordan measure, so that every definition is
  motivated before it is made;
- **Capiński & Kopp**, *Measure, Integral and Probability* — the
  probabilistic side: random variables, independence, conditional
  expectation, martingales, limit theorems.

The repository holds three kinds of documents.

- **The book** (`book/`) explains each topic once, in the order that seemed
  clearest, taking from each textbook the route that best shows why the
  definitions are what they are. Each chapter ends with a box giving the
  matching sections of the three textbooks, and with exercises. The
  solutions are in a separate volume.
- **The reading guides** (`guides/`), one per textbook. A guide does not
  explain the theory again. For each chapter of its textbook it says where
  the material is in the book, what the author does differently, what to
  watch for in the text (misprints, missing hypotheses, sketched
  arguments), and it solves the exercises of the
  textbook: all of them for Capiński & Kopp; about a third for Axler and Tao,
  with a hint for each of the others.
- **The Essentials** (`book/essentials.tex`), a revision volume: for each
  chapter of the book, the definitions, statements, methods, proofs worth
  knowing, classic examples, pitfalls and typical exercises, ranked by
  stars (0 to 3), without the full proofs. Every box can be read on its
  own; its corner gives the number and page of the result in the book.

The guide to Capiński & Kopp covers all eight chapters, the guide to Axler
his measure theory chapters (1–7, 9, 12), and the guide to Tao Sections
1.1–1.7 and the related articles 2.2–2.4. The Essentials cover all 17
chapters.

The PDFs are rebuilt by GitHub Actions on every push to `main`:

- [the book](https://github.com/CL-BZH/measure-theory/releases/download/latest/Measure_Theory.pdf)
- [solutions to the exercises of the book](https://github.com/CL-BZH/measure-theory/releases/download/latest/Measure_Theory_Solutions.pdf)
- [the Essentials](https://github.com/CL-BZH/measure-theory/releases/download/latest/Measure_Theory_Essentials.pdf) (revision volume)
- [reading guide to Capiński & Kopp](https://github.com/CL-BZH/measure-theory/releases/download/latest/Guide_Capinski_Kopp.pdf)
- [reading guide to Axler](https://github.com/CL-BZH/measure-theory/releases/download/latest/Guide_Axler.pdf)
- [reading guide to Tao](https://github.com/CL-BZH/measure-theory/releases/download/latest/Guide_Tao.pdf)

## Contents of the book

**Part I — Measure**

1. Why Measure Theory?
2. Lebesgue Outer Measure
3. Lebesgue Measurable Sets
4. Abstract Measure Spaces
5. Measurable Functions

**Part II — Integration**

6. The Lebesgue Integral
7. Riemann and Lebesgue
8. Product Measures and Fubini–Tonelli
9. Modes of Convergence
10. Differentiation
11. Signed Measures and the Radon–Nikodym Theorem
12. *Lᵖ* Spaces

**Part III — Probability**

13. Probability Spaces and Independence
14. Expectation and Distributions
15. Conditional Expectation
16. Martingales
17. Limit Theorems

## Concordance

Where each topic is in the book and in the three textbooks (sections of
Axler and Tao; sections, or chapters in bold, of Capiński & Kopp). A dash
means that the textbook does not treat the topic.

| Topic | Book | Axler | Tao | Capiński & Kopp |
|---|---|---|---|---|
| Riemann integral and its failures | 1 | 1A–1B | 1.1.3 | 1.2 |
| Why countable additivity; choosing a number at random | 1 | — | — | 1.3 |
| Elementary measure, Jordan measure | 1 | — | 1.1.1–1.1.2 | — |
| Lebesgue outer measure, null sets, Cantor set | 2 | 2A, 2D (Cantor set) | 1.2 (opening), 1.2.1 | 2.1–2.2 |
| Lebesgue measurable sets, Borel sets of ℝ | 3 | 2B, 2D | 1.2.2 | 2.3–2.5 |
| Non-measurable sets | 3 | 2A | 1.2.3 | Appendix |
| σ-algebras, abstract measures | 4 | 2B–2C | 1.4.1–1.4.3 | 2.5, 2.6.1 |
| Outer measures, Carathéodory extension, Lebesgue–Stieltjes | 4 | — | 1.7.1–1.7.3 | 7.3.1 |
| Measurable functions, random variables | 5 | 2B, 2E | 1.3.2, 1.4.4 | **3** |
| Egorov, Luzin (Littlewood's principles) | 5 | 2E | 1.3.5 | — |
| Integral, monotone and dominated convergence | 6 | 3A–3B | 1.3.1, 1.3.3–1.3.4, 1.4.4–1.4.5 | 4.1–4.4 |
| Riemann vs Lebesgue, approximation | 7 | 3B | 1.3.2–1.3.5 | 4.5–4.6 |
| Product measures, Fubini–Tonelli | 8 | 5A–5C | 1.7.4 | 6.1–6.4 |
| Modes of convergence | 9 | 2E, 7B (7.23) | 1.5 | 8.1, 8.2.1, 8.2.3 (Theorem 8.15) |
| Differentiation, bounded variation, absolute continuity | 10 | 4A–4B | 1.6 | 7.3.2–7.3.4 |
| Signed measures, Radon–Nikodym | 11 | 9A–9B | — (in *An Epsilon of Room, I*: 1.2) | 7.1–7.2, 7.3.4 |
| *Lᵖ* spaces | 12 | 7A–7B, 8A–8B, 9B (dual of *Lᵖ*) | — (in *An Epsilon of Room, I*: 1.3–1.4) | 5.1–5.3 |
| Independence, Borel–Cantelli, Kolmogorov extension | 13 | 12 | 1.4.5 (first Borel–Cantelli lemma), 2.3–2.4 | 2.6, 3.5, 5.4.2, 6.5.2, 8.2.3 |
| Expectation, distributions, characteristic functions | 14 | 12 | 2.3 | 3.5.3, 4.7, 5.4.1–5.4.2, 6.5 |
| Conditional expectation | 15 | 12 (conditional probability only) | — | 5.4.3, 6.5.3, 7.4.1 |
| Martingales | 16 | — | — | 7.4.2 |
| Laws of large numbers, central limit theorem | 17 | 12 (weak law only) | 1.5 (convergence in distribution only) | 8.2 |

## Repository layout

```
book/
  main.tex            the book
  solutions.tex       the solutions volume (reads numbers from main.aux)
  essentials.tex      the Essentials volume (reads numbers from main.aux)
  chapters.tex        one \include per chapter
  chapters/           one file per chapter
  solutions/          one file of solutions per chapter
  essentials/         one file of Essentials per chapter
  frontmatter/        preface, the companion books
  figures/            TikZ fragments generated by tools/
guides/
  capinski-kopp/      reading guide to Capiński & Kopp
  axler/              reading guide to Axler
  tao/                reading guide to Tao
tex/                  packages and visual style shared by all documents
tools/                scripts that compute the data of some figures
references/           the three textbooks and other sources (no PDFs)
STYLE.md              environments, notation and writing conventions
```

## Building

A TeX Live installation with `latexmk` is enough. The solutions volume, the
Essentials and the guides read chapter and result numbers from `book/main.aux`, so the
book is built first (the Makefiles do it).

```sh
cd book
make                                    # the book -> main.pdf
make chapter CH=chapters/01-why-measure # one chapter -> chapter.pdf
make solutions                          # the book, then solutions.pdf
make essentials                         # the book, then essentials.pdf
cd ../guides/capinski-kopp
make                                    # the book, then the guide
```

The data of the quantitative figures are computed by scripts in `tools/`
(no dependencies beyond Python 3), for example:

```sh
python3 tools/disk_grid.py        # grid approximations of the disk (Ch. 1)
python3 tools/cantor_function.py  # graph of the Cantor function (book and guide)
python3 tools/chapters_02_17_figures.py  # figures of Chapters 2 to 17
python3 tools/chapters_09_12_figures.py  # further figures of Chapters 9 to 12
python3 tools/check_figures.py    # rerun all scripts; report stale files
```

The numbers that captions, tables and text quote from these computations
are written by the same scripts to `book/figures/<name>-values.tex` and
quoted as `\figval{name}{key}`, so they cannot drift from the data.

## Conventions

Every result that is stated is proved; a definition only defines; after
definitions and proofs, a box says in words what they mean; computations
are written first as an expression, then with numbers; figures stand on
their own. Exercise statements of the textbooks are restated in our own
words and referred to by number. See [`STYLE.md`](STYLE.md).

## Related

[Real Analysis](https://github.com/CL-BZH/real-analysis), the foundation of
this series, which covers the prerequisites (including the Riemann integral
and Lebesgue's criterion) and, in Chapters 4 and 8, summable families and
their comparison with series and improper integrals.

[Advanced Calculus for Machine Learning](https://github.com/CL-BZH/advanced-calculus-for-ml),
whose Part IV covers measure and integration more briefly, oriented to
machine learning.

## License

MIT; see [`LICENSE`](LICENSE).
