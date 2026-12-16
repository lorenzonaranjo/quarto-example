# quarto-example

A small course website, Finance 101, made of text files and built with [Quarto](https://quarto.org). The built site is at <https://lorenzonaranjo.github.io/quarto-example/>.

It is the example for the essays in [My AI Experience](https://www.lorenzonaranjo.com/ai/).

## What is here

- `_quarto.yml` holds the settings: the title, the menu on the side, and the two outputs of every page, a web page and a PDF.
- `index.qmd` is the home page.
- `chapters/` has three chapters. Each is one text file with the text, the formulas and the Python code that computes its numbers and draws its figures.
- `problems/` has a problem set. Its solutions are written in the same file and appear only in a separate build.
- `slides/` has one set of slides, also a text file.
- `papers/` has a few pages of three sources that may be copied freely, and `references.bib` has their entries. The file `papers/README.md` says where each comes from and how to check a sentence against it.
- `CLAUDE.md` holds the rules that Claude reads at the start of a session in this folder: where the sources are, how they are named, and that every claim about a source is checked against its PDF. It is why a short request is enough.
- `_macros.qmd` and `finance.py` are shared by every page: the first defines the notation, the second the formulas.

## Building it

Install Quarto, Python, `numpy`, `matplotlib` and `ipykernel`. Then, in this folder:

```bash
quarto render
```

builds the site in `_site`, and

```bash
quarto render --profile solutions --to typst
```

builds the problem set with its solutions in `_solutions`, which is not part of the site.

## The first version

The site started as one page and two files. That version is kept under the tag [`one-page`](https://github.com/lorenzonaranjo/quarto-example/tree/one-page).
