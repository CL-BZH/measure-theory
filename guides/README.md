# Reading guides

One guide per textbook. A guide follows its textbook chapter by chapter and
does not explain the theory again (that is the job of the book in
`book/`). For each chapter it gives:

1. **Where it is in the book** — a table matching sections to chapters and
   results of the book;
2. **What the author does differently** — definitions, proof strategies,
   notation, order of results;
3. **Points to watch** — misprints, missing hypotheses, sketched
   arguments;
4. **Exercises** — solutions or hints, each exercise restated in our own
   words and referred to by its number in the textbook.

| Guide | Textbook | Covers |
| --- | --- | --- |
| `capinski-kopp/` | Capiński & Kopp, *Measure, Integral and Probability*, 2nd ed. | Chapters 1–8 (all exercises solved) |
| `axler/` | Axler, *Measure, Integration & Real Analysis* | Chapters 1–7, 9, 12 (selected exercises solved, hints for the rest) |
| `tao/` | Tao, *An Introduction to Measure Theory* | Sections 1.1–1.7, 2.2–2.4 (selected exercises solved, hints for the rest) |

A guide reads the chapter and result numbers of the book from
`book/main.aux`; its Makefile builds the book first.
