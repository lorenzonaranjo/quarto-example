# The papers library

This folder holds the sources that the course cites, as PDF files. It is a small copy of the library described in the essay [A Library the Model Can Read](https://www.lorenzonaranjo.com/ai/posts/papers-library.html): each source is stored once, in a folder for its topic, and is named `Author-ShortTitle-Year.pdf`. The entries in `references.bib`, at the top of the repository, are written from these files.

Only sources that may be copied freely are here. Each file is an excerpt of a few pages, enough to check a sentence against.

| File | Pages | What it is |
|:-----|:------|:-----------|
| `time-value/Dahlquist-PrinciplesFinance-2026.pdf` | 6 | A current textbook. The text can be searched as it is. |
| `time-value/Fisher-TheoryInterest-1930.pdf` | 5 | Scanned pages with no text. They must be read by character recognition before they can be searched. |
| `annuities/Halley-EstimateDegreesMortality-1693.pdf` | 15 | Scanned pages in the type of 1693. Character recognition reads them poorly. |

## Checking a sentence against a source

The textbook can be searched directly.

```bash
pdftotext papers/time-value/Dahlquist-PrinciplesFinance-2026.pdf - | grep -n -i 'compound interest'
```

The same command finds nothing in the two scans, because they are pictures of pages. Character recognition adds the text. The command below writes a copy of the Fisher excerpt that can be searched.

```bash
ocrmypdf papers/time-value/Fisher-TheoryInterest-1930.pdf fisher.pdf
pdftotext fisher.pdf - | grep -n -i 'capital value'
```

In the Halley scan the long s of the period is read as an f, so a search for "ascertain" finds nothing and a search for "afcertain" does. A scan like this one has to be read from the image of the page.

The script in this folder tells the two cases apart without reading the pages. It computes the share of the words in a file that are English words.

```bash
ocrmypdf papers/annuities/Halley-EstimateDegreesMortality-1693.pdf halley.pdf
python papers/check-text-layer.py fisher.pdf halley.pdf
```

It reports the copy of Fisher as `ok` and the copy of Halley as `poorly read`.

## Sources and licences

### Dahlquist and Knight, *Principles of Finance*, second edition (OpenStax, 2026)

The file is the licence page of the book followed by book pages 187 to 191: the opening of Chapter 7 and Sections 7.1 and 7.2. The pages are unchanged. The whole book is at <https://openstax.org/details/books/principles-finance-2e>. Access for free at openstax.org.

The book is © 2026 Rice University and is licensed under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)). This excerpt is shared under the same licence.

### Irving Fisher, *The Theory of Interest* (Macmillan, 1930)

The file is the title page, the copyright page and book pages 14 to 16, which hold the section "Discounting is Fundamental". The book was published in March 1930 and is in the public domain in the United States. The pages were taken from the scan at <https://archive.org/details/bwb_T5-AFM-139> and saved as images, without the text that the Internet Archive had added.

### Edmond Halley, "An Estimate of the Degrees of the Mortality of Mankind" (1693)

The file is the whole article, pages 596 to 610 of the *Philosophical Transactions of the Royal Society of London*. It is in the public domain. The scan is the one at <https://archive.org/details/paper-doi-10_1098_rstl_1693_0007>, with the line of text stamped on its first page removed so that the file holds images only. The page images were stored again without JBIG2 compression, which the PDF viewer on GitHub does not show. The first page begins with the end of the preceding article.
