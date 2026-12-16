# Rules for this repository

Claude reads this file at the start of every session in this folder. It holds the context that lets a short request, such as "check the cites in the annuities chapter", do its work. Other tools read a file of the same kind under another name.

## The site

- This is a Quarto website for a small course, Finance 101. The chapters are in `chapters/`, the problem set in `problems/` and the slides in `slides/`. `README.md` describes the files.
- Render one page by name, for example `quarto render chapters/annuities.qmd`. Render the whole site only when asked.
- Numbers in the text are computed by the Python code of the page, with the formulas in `finance.py`. Do not type a computed number by hand.

## Sources

- The sources that the course cites are PDF files in `papers/<topic>/`, named `Author-ShortTitle-Year.pdf`: the first author's surname, the first few significant words of the title, and the year. Find one with `find papers -iname 'Author-*'`.
- Never write about a source from memory. Check every claim about a cited source against its PDF, and quote the passage that supports it, with its page, or say that there is none. The author of the page decides what to do with a claim that has no passage.
- Search the text of a PDF with `pdftotext file.pdf - | grep`. A quotation can be split between two lines of the text, so search for a few distinctive words and read the lines around the match.
- A scan holds pictures of pages and no text. `ocrmypdf file.pdf copy.pdf` writes a copy with text. Write such copies in a temporary folder outside the repository: the scans in `papers/` are kept as they are.
- After character recognition, run `python papers/check-text-layer.py copy.pdf`. A verdict of `poorly read` means the text cannot be trusted. Then read the pages as images: `pdftoppm -r 150 -f 7 -l 7 -png copy.pdf page` writes PDF page 7 as a picture. For a page or two, read them in the session. For a whole paper, give the pictures to a second agent on the cheapest model that does the job.
- The text of a scan, whoever produced it, is a guide for finding a passage. Confirm every number, formula and quotation on the image of the page. The page number in a citation is the one printed on the page, which is rarely the page number of the PDF. When a quotation comes from old print, give it in modern spelling and say so.
- An entry in `references.bib` is written from the title page of the PDF: authors, title, journal, volume and pages as printed. Leave out what the PDF does not show, and say so in a comment. Checking a citation includes checking its entry.
- Add a source to `papers/` only if it may be copied freely, and record its origin and licence in `papers/README.md`.

## Working

- When a correction looks like a rule worth keeping, propose its wording for this file and wait for an answer.
- Commit and push only when asked. The site is published with `quarto publish gh-pages`, also only when asked.
