# quarto-example

A website made of two text files and built with [Quarto](https://quarto.org).

- `_quarto.yml` holds the settings: the folder is a website, and every page is built as a web page and as a PDF.
- `index.qmd` is the page: a sentence with a formula, a figure drawn by Python code inside the file, and a number computed by that code.

The built site is at <https://lorenzonaranjo.github.io/quarto-example/>.

To build it on your own computer, install Quarto, Python, `numpy`, `matplotlib` and `ipykernel`, then run `quarto render` in this folder.

This is the example from the essays in [My AI Experience](https://www.lorenzonaranjo.com/ai/).
