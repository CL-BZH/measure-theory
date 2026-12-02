"""Write the placeholder files of the chapters that are not drafted yet.

Each placeholder has the chapter title, its label, a subtitle, the planned
contents and the matching sections of the three books.  A placeholder is
only written if the file does not exist, so drafted chapters are never
overwritten.  Run from the repository root:  python3 tools/make_placeholders.py
"""
import textwrap
from pathlib import Path

CHAPTERS = [
    # (number, slug, title, subtitle, planned contents, Axler, Tao, C&K)
    (2, "outer-measure", "Lebesgue Outer Measure",
     "Covering a set by countably many boxes",
     ["Lebesgue outer measure on $\\R^d$: countable covers by boxes",
      "the outer measure of a box is its volume (Heine--Borel)",
      "monotonicity, countable subadditivity, translation invariance",
      "null sets; countable sets are null; the Cantor set is null and "
      "uncountable",
      "outer measure is not additive on all sets (forward reference to "
      "the Vitali set)"],
     "2A", "\\S1.2 (opening), \\S1.2.1", "2.1--2.2"),
    (3, "measurable-sets", "Lebesgue Measurable Sets",
     "The sets on which outer measure is countably additive",
     ["two definitions: approximation by open sets (Tao) and the "
      "Carath\\'eodory criterion (Axler, Capi\\'nski \\& Kopp), and their "
      "equivalence",
      "the measurable sets form a $\\sigma$-algebra containing the Borel "
      "sets; countable additivity",
      "regularity: $G_\\delta$ and $F_\\sigma$ approximations",
      "continuity from below and from above",
      "Jordan measurable sets are Lebesgue measurable, with the same "
      "measure",
      "the Cantor function; a non-measurable set (Vitali)"],
     "2D", "\\S1.2.2--1.2.3", "2.3--2.5; Appendix"),
    (4, "measure-spaces", "Abstract Measure Spaces",
     "Measures on any set, and how to build them",
     ["$\\sigma$-algebras, generated $\\sigma$-algebras, Borel sets",
      "measures and their properties; completion",
      "outer measures and Carath\\'eodory's extension theorem",
      "uniqueness of measures: the $\\pi$-$\\lambda$ theorem",
      "Lebesgue--Stieltjes measures and distribution functions",
      "probability spaces as measure spaces of total mass one"],
     "2B--2C", "\\S1.4.1--1.4.3, \\S1.7.1--1.7.3",
     "2.5, 2.6.1, 7.3.1"),
    (5, "measurable-functions", "Measurable Functions",
     "Functions compatible with the $\\sigma$-algebras",
     ["measurable maps; the extended real line",
      "operations preserving measurability; limits of measurable "
      "functions",
      "approximation by simple functions",
      "random variables, the $\\sigma$-algebra they generate, "
      "distributions",
      "Egorov's and Luzin's theorems (Littlewood's principles)"],
     "2B, 2E", "\\S1.3.2, \\S1.3.5, \\S1.4.4", "3.1--3.5"),
    (6, "integral", "The Lebesgue Integral",
     "From simple functions to integrable functions",
     ["integral of simple and of non-negative measurable functions",
      "monotone convergence theorem; Fatou's lemma",
      "integrable functions; linearity",
      "dominated convergence theorem; sets of measure zero"],
     "3A--3B", "\\S1.3.1, \\S1.3.3--1.3.4, \\S1.4.4--1.4.5",
     "4.1--4.4"),
    (7, "riemann-lebesgue", "Riemann and Lebesgue",
     "What the new integral keeps and what it adds",
     ["Riemann integrable functions are Lebesgue integrable, with the "
      "same integral",
      "Lebesgue's criterion for Riemann integrability",
      "improper integrals",
      "approximation by step and continuous functions",
      "the completion of the Riemann theory"],
     "3B", "\\S1.1.3, \\S1.3.3--1.3.5", "4.5--4.6"),
    (8, "products", "Product Measures and Fubini--Tonelli",
     "Measures on products and iterated integrals",
     ["product $\\sigma$-algebras; the monotone class theorem",
      "product measures",
      "Tonelli's and Fubini's theorems",
      "Lebesgue measure on $\\R^d$ as a product"],
     "5A--5C", "\\S1.7.4", "6.1--6.4"),
    (9, "convergence", "Modes of Convergence",
     "Pointwise, almost everywhere, in measure, in $L^1$",
     ["almost everywhere and almost uniform convergence; Egorov",
      "convergence in measure",
      "convergence in $L^1$; uniform integrability",
      "the typewriter and escape-to-infinity examples"],
     "2E", "\\S1.5", "8.1"),
    (10, "differentiation", "Differentiation",
     "The fundamental theorem of calculus for the Lebesgue integral",
     ["the Vitali covering lemma; the Hardy--Littlewood maximal "
      "inequality",
      "the Lebesgue differentiation theorem; density points",
      "functions of bounded variation; absolutely continuous functions",
      "the fundamental theorem of calculus"],
     "4A--4B", "\\S1.6", "7.3.2--7.3.3"),
    (11, "signed-rn", "Signed Measures and the Radon--Nikodym Theorem",
     "Densities and the decomposition of measures",
     ["signed measures; the Hahn and Jordan decompositions",
      "absolute continuity and singularity; the Lebesgue decomposition",
      "the Radon--Nikodym theorem; densities"],
     "9A--9B", "not covered (see An Epsilon of Room, \\S1.2)",
     "7.1--7.2, 7.3.4"),
    (12, "lp", "\\texorpdfstring{$L^p$}{Lp} Spaces",
     "Integrable functions as vectors",
     ["H\\\"older's and Minkowski's inequalities",
      "$L^p$ as a Banach space; completeness (Riesz--Fischer)",
      "$L^2$ as a Hilbert space; orthogonal projection",
      "duality of $L^p$ and $L^q$"],
     "7A--7B (with 6 and 8)", "not covered (see An Epsilon of Room)",
     "5.1--5.3"),
    (13, "probability-spaces", "Probability Spaces and Independence",
     "Events, $\\sigma$-algebras and independence",
     ["events and probability measures",
      "independence of events, of $\\sigma$-algebras, of random "
      "variables",
      "the Borel--Cantelli lemmas; Kolmogorov's zero--one law",
      "infinite products and the Kolmogorov extension theorem"],
     "12", "\\S2.3--2.4", "2.6, 3.5, 5.4.2, 6.5.2, 8.2.3"),
    (14, "expectation", "Expectation and Distributions",
     "Integrals with respect to a probability measure",
     ["expectation as an integral; moments",
      "distributions and densities; change of variables",
      "joint distributions; independence and products",
      "characteristic functions"],
     "12", "\\S2.3", "3.5.3, 4.7, 5.4.1, 6.5.1, 6.5.4"),
    (15, "conditional-expectation", "Conditional Expectation",
     "Best predictions given partial information",
     ["conditioning on an event and on a partition",
      "conditional expectation as an orthogonal projection in $L^2$",
      "conditional expectation via the Radon--Nikodym theorem",
      "properties: tower rule, taking out what is known, Jensen"],
     "12 (conditional probability only)", "not covered",
     "5.4.3, 6.5.3, 7.4.1"),
    (16, "martingales", "Martingales",
     "Fair games in discrete time",
     ["filtrations, adapted processes, martingales",
      "stopping times; optional stopping",
      "Doob's inequalities; martingale convergence"],
     "not covered", "not covered", "7.4.2--7.4.3"),
    (17, "limit-theorems", "Limit Theorems",
     "Laws of large numbers and the central limit theorem",
     ["convergence in probability and almost surely",
      "weak and strong laws of large numbers",
      "weak convergence of distributions",
      "the central limit theorem"],
     "12 (weak law only)", "not covered", "8.2"),
]

TEMPLATE = r"""% Chapter {num}: {title} -- not written yet
\chapter{{{title}}}
\label{{ch:{slug}}}
\chaptersubtitle{{{subtitle}}}

\begin{{chapterplan}}
\begin{{itemize}}
{items}
\end{{itemize}}
\end{{chapterplan}}

\begin{{sources}}
\begin{{tabular}}{{@{{}}ll@{{}}}}
Axler & {axler} \\
Tao & {tao} \\
Capi\'nski \& Kopp & {ck}
\end{{tabular}}
\end{{sources}}
"""


def main() -> None:
    root = Path(__file__).resolve().parent.parent / "book" / "chapters"
    for num, slug, title, subtitle, items, axler, tao, ck in CHAPTERS:
        path = root / f"{num:02d}-{slug}.tex"
        if path.exists():
            continue
        body = "\n".join(textwrap.fill(f"\\item {it}", width=78,
                                        initial_indent="  ",
                                        subsequent_indent="        ",
                                        break_on_hyphens=False,
                                        break_long_words=False)
                          for it in items)
        path.write_text(TEMPLATE.format(
            num=num, slug=slug, title=title, subtitle=subtitle,
            items=body, axler=axler, tao=tao, ck=ck))
        print("wrote", path.name)


if __name__ == "__main__":
    main()
