# 1. Hello World

![](img/undraw_around_the_world.png)

Create a one-page PDF that says “Hello World!” You'll use the same four steps throughout the book: make a document, add a page, lay out the content, and write the file.

## 1.1 Run the example

Install borb first using the [setup instructions](../README.md#get-started). Copy this example into a Python file and run it, or open the notebook.

```python
# snippet_01_01.ipynb
from borb.pdf import Document, Page, Paragraph, PDF, SingleColumnLayout

document = Document()
page = Page()
document.append_page(page)

layout = SingleColumnLayout(page)
layout.append_layout_element(Paragraph("Hello World!"))

PDF.write(what=document, where_to="output.pdf")
```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/01/ipynb/snippet_01_01.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

Open `output.pdf` in your current directory. It contains one page with “Hello World!” near the top.

![Hello World! printed near the top of a PDF page](img/snippet_01_01.png)

## 1.2 What each object does

- A `Document` holds the pages. A new `Page` only becomes part of the document when you append it.
- `SingleColumnLayout` places content down the page. Appending a `Paragraph` to the layout puts the text on that page.
- `PDF.write` writes the whole document, including its pages, to the filename you pass as `where_to`.

Change the text and run it again to see what changes in the PDF. Then try the [exercises](EXERCISES_01.md) or go to [Chapter 2: Text](../02/README.md).
