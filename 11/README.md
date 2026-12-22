# 11. Working with existing PDFs

![Illustration of searching documents](img/undraw_file_search.png)

Use this chapter to read metadata, extract content, and change page order. Each example creates a small PDF locally and reopens it, so there is nothing to download. Run the examples in a directory you can write to; they overwrite their own named outputs. To process a file you already have, skip the sample creation and change the path passed to `PDF.read()`.

Install `borb` before running the examples. The image example also needs `Pillow`, and the color filter example needs the newer reader from GitHub.

<a id="getting-meta-information-from-a-pdf"></a>

## Read document metadata

Read a PDF with `PDF.read()`, then ask the document for its information fields. A missing field returns `None`. Metadata can be changed by the creator; it does not prove a PDF’s origin.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/11/ipynb/snippet_11_01.ipynb)

```python3
# snippet_11_01.ipynb
from borb.pdf import Document, Page, Paragraph, PDF, SingleColumnLayout
from borb.pdf.primitives import name

sample = Document()
page = Page()
sample.append_page(page)
SingleColumnLayout(page).append_layout_element(Paragraph("Inventory"))
sample["Trailer"]["Info"][name("Title")] = "Inventory report"
sample["Trailer"]["Info"][name("Author")] = "Warehouse team"
PDF.write(what=sample, where_to="11-01-input.pdf")

document = PDF.read("11-01-input.pdf")
print(document.get_title())
print(document.get_author())
print(document.get_subject())
```

This prints `Inventory report`, `Warehouse team`, and `None`, in that order. On your own files, you can also call `get_creation_date()`, `get_modification_date()`, and `get_producer()`.

<a id="getting-text-from-an-existing-pdf"></a>

## Extract text

`Source` reads the page content and passes events to `GetText`. The result maps zero-based page indexes to text. A scanned page with no text layer usually needs OCR instead.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/11/ipynb/snippet_11_02.ipynb)

```python3
# snippet_11_02.ipynb
from borb.pdf import (
    Document, GetText, Page, Paragraph, PDF, Pipeline, SingleColumnLayout, Source,
)

sample = Document()
page = Page()
sample.append_page(page)
SingleColumnLayout(page).append_layout_element(Paragraph("Inventory: 12 crates"))
PDF.write(what=sample, where_to="11-02-input.pdf")

document = PDF.read("11-02-input.pdf")
text_by_page = Pipeline([Source(), GetText()]).process(document)
print(text_by_page.get(0, ""))
```

This prints `Inventory: 12 crates`. For an image-only PDF, see the [OCR example](../12/#borb_ocr).

<a id="filtering-by-font"></a>

## Filter text by font

Place a filter between `Source` and `GetText`. `ByFont` matches the font’s PDF `Name` entry; this sample uses `F1` for Helvetica and `F2` for Courier. These resource names can vary by document.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/11/ipynb/snippet_11_03.ipynb)

```python3
# snippet_11_03.ipynb
from borb.pdf import (
    ByFont, Document, GetText, Page, Paragraph, PDF, Pipeline,
    SingleColumnLayout, Source, Standard14Fonts,
)

sample = Document()
page = Page()
sample.append_page(page)
layout = SingleColumnLayout(page)
layout.append_layout_element(Paragraph("Inventory", font=Standard14Fonts.get("Helvetica")))
layout.append_layout_element(Paragraph("There are 12 crates.", font=Standard14Fonts.get("Courier")))
PDF.write(what=sample, where_to="11-03-input.pdf")

document = PDF.read("11-03-input.pdf")
text_by_page = Pipeline([Source(), ByFont("F1"), GetText()]).process(document)
print(text_by_page.get(0, ""))
```

Only `Inventory` is printed.

<a id="filtering-by-font_color"></a>

## Filter text by color

`ByFontColor` selects text whose color is close to the requested color. This is a color match, not a way to find annotation objects. Use a current checkout of borb for this example: the 3.0.9 PyPI wheel reads the stroke color of filled text, so it does not find the red line.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/11/ipynb/snippet_11_04.ipynb)

```python3
# snippet_11_04.ipynb
from borb.pdf import (
    ByFontColor, Document, GetText, Page, Paragraph, PDF, Pipeline,
    SingleColumnLayout, Source, X11Color,
)

sample = Document()
page = Page()
sample.append_page(page)
layout = SingleColumnLayout(page)
layout.append_layout_element(Paragraph("Reorder this item.", font_color=X11Color.RED))
layout.append_layout_element(Paragraph("This item is in stock.", font_color=X11Color.BLACK))
PDF.write(what=sample, where_to="11-04-input.pdf")

document = PDF.read("11-04-input.pdf")
text_by_page = Pipeline([Source(), ByFontColor(X11Color.RED), GetText()]).process(document)
print(text_by_page.get(0, ""))
```

Only `Reorder this item.` is printed.

<a id="filtering-by-font_size"></a>

## Filter text by font size

Use `ByFontSize` to select an inclusive size range. Omit the upper bound when you want everything from a minimum size upward.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/11/ipynb/snippet_11_05.ipynb)

```python3
# snippet_11_05.ipynb
from borb.pdf import (
    ByFontSize, Document, GetText, Page, Paragraph, PDF, Pipeline,
    SingleColumnLayout, Source,
)

sample = Document()
page = Page()
sample.append_page(page)
layout = SingleColumnLayout(page)
layout.append_layout_element(Paragraph("Inventory", font_size=20))
layout.append_layout_element(Paragraph("There are 12 crates.", font_size=10))
PDF.write(what=sample, where_to="11-05-input.pdf")

document = PDF.read("11-05-input.pdf")
text_by_page = Pipeline([Source(), ByFontSize(min_font_size=18), GetText()]).process(document)
print(text_by_page.get(0, ""))
```

Only the larger `Inventory` heading is printed.

<a id="applying-a-regular-expression-to-a-pdf"></a>

## Find text with a regular expression

`Regex` finds matches by page and keeps their position information. Use `group()` when you only need the matching text.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/11/ipynb/snippet_11_06.ipynb)

```python3
# snippet_11_06.ipynb
from borb.pdf import Document, Page, Paragraph, PDF, Pipeline, Regex, SingleColumnLayout, Source

sample = Document()
page = Page()
sample.append_page(page)
SingleColumnLayout(page).append_layout_element(Paragraph("Invoice INV-1042 is ready."))
PDF.write(what=sample, where_to="11-06-input.pdf")

document = PDF.read("11-06-input.pdf")
matches_by_page = Pipeline([Source(), Regex(r"INV-\d{4}")]).process(document)
print([match.group() for match in matches_by_page.get(0, [])])
```

This prints `["INV-1042"]` (with the usual Python list representation).

<a id="getting-keywords-from-a-pdf"></a>

## Rank keywords across pages

`GetKeywordsByPagewiseTFIDF` ranks terms using how often they occur and how widely they appear across the document’s pages. The result is a dictionary of terms and scores, not a summary.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/11/ipynb/snippet_11_07.ipynb)

```python3
# snippet_11_07.ipynb
from borb.pdf import (
    Document, GetKeywordsByPagewiseTFIDF, Page, Paragraph, PDF,
    Pipeline, SingleColumnLayout, Source,
)

sample = Document()
for text in ("harbor cargo cargo cargo", "harbor cranes cranes"):
    page = Page()
    sample.append_page(page)
    SingleColumnLayout(page).append_layout_element(Paragraph(text))
PDF.write(what=sample, where_to="11-07-input.pdf")

document = PDF.read("11-07-input.pdf")
keywords = Pipeline([Source(), GetKeywordsByPagewiseTFIDF(2)]).process(document)
print(list(keywords))
```

This prints `["cargo", "cranes"]`. In this example, `harbor` appears on both pages, so it is less useful for distinguishing them.

<a id="getting-images-from-an-existing-pdf"></a>

## Extract images

`GetImages` returns the images it can decode, grouped by zero-based page index. It does not render the full page or turn drawn vector shapes into image files, and it can raise an error for an unsupported image encoding. This example needs Pillow.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/11/ipynb/snippet_11_08.ipynb)

```python3
# snippet_11_08.ipynb
from PIL import Image as PILImage

from borb.pdf import (
    Document, GetImages, Image, Page, PDF, Pipeline, SingleColumnLayout, Source,
)

sample = Document()
page = Page()
sample.append_page(page)
tile = PILImage.new("RGB", (32, 16), "#336699")
SingleColumnLayout(page).append_layout_element(
    Image(bytes_path_pil_image_or_url=tile, size=(64, 32))
)
PDF.write(what=sample, where_to="11-08-input.pdf")

document = PDF.read("11-08-input.pdf")
images_by_page = Pipeline([Source(), GetImages()]).process(document)
for index, image in enumerate(images_by_page.get(0, []), start=1):
    image.save(f"11-08-image-{index}.png")
```

The example writes `11-08-image-1.png`. The PNG contains the embedded image, not its 64-by-32-point placement on the page.

<a id="debugging-a-pdf"></a>

## Inspect a PDF as GraphML

`GetDocumentAsGraphML` writes a graph of the PDF objects and how they relate. Use it when you need to inspect the document structure rather than the visible page.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/11/ipynb/snippet_11_09.ipynb)

```python3
# snippet_11_09.ipynb
from borb.pdf import (
    Document, GetDocumentAsGraphML, Page, Paragraph, PDF,
    Pipeline, SingleColumnLayout, Source,
)

sample = Document()
page = Page()
sample.append_page(page)
SingleColumnLayout(page).append_layout_element(Paragraph("Inventory"))
PDF.write(what=sample, where_to="11-09-input.pdf")

document = PDF.read("11-09-input.pdf")
Pipeline([Source(), GetDocumentAsGraphML(where_to="11-09-structure.graphml")]).process(document)
```

Open `11-09-structure.graphml` in a GraphML viewer to explore the object graph.

<a id="merging-two-or-more-pdfs"></a>

## Merge PDF pages

Read each input, append its pages to a new document in the order you want, and write the result to a new path. `append_document()` reuses the page objects, so read fresh copies if you also plan to edit a source document.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/11/ipynb/snippet_11_10.ipynb)

```python3
# snippet_11_10.ipynb
from borb.pdf import Document, Page, Paragraph, PDF, SingleColumnLayout

for filename, text in (
    ("11-10-cover.pdf", "Inventory report"),
    ("11-10-details.pdf", "There are 12 crates."),
):
    sample = Document()
    page = Page()
    sample.append_page(page)
    SingleColumnLayout(page).append_layout_element(Paragraph(text))
    PDF.write(what=sample, where_to=filename)

merged = Document()
merged.append_document(PDF.read("11-10-cover.pdf"))
merged.append_document(PDF.read("11-10-details.pdf"))
PDF.write(what=merged, where_to="11-10-merged.pdf")

print(PDF.read("11-10-merged.pdf").get_number_of_pages())
```

This prints `2`. This is a page merge; it is not a merge of document-level metadata or bookmarks.

<a id="adding-and-removing-pages-to-a-pdf"></a>

## Add or remove pages

Use `pop_page()` to remove a page by its zero-based index. To add a new cover, start an output document with the cover and append the remaining pages in order.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/11/ipynb/snippet_11_11.ipynb)

```python3
# snippet_11_11.ipynb
from borb.pdf import (
    Document, GetText, Page, Paragraph, PDF, Pipeline, SingleColumnLayout, Source,
)

sample = Document()
for text in ("Draft cover", "Inventory details"):
    page = Page()
    sample.append_page(page)
    SingleColumnLayout(page).append_layout_element(Paragraph(text))
PDF.write(what=sample, where_to="11-11-input.pdf")

original = PDF.read("11-11-input.pdf")
original.pop_page(0)

updated = Document()
replacement = Page()
updated.append_page(replacement)
SingleColumnLayout(replacement).append_layout_element(Paragraph("Final cover"))
updated.append_document(original)
PDF.write(what=updated, where_to="11-11-edited.pdf")

edited = PDF.read("11-11-edited.pdf")
text_by_page = Pipeline([Source(), GetText()]).process(edited)
print(text_by_page[0], text_by_page[1], sep="\n")
```

The edited copy starts with `Final cover`, followed by `Inventory details`. The input file stays unchanged.

## Split a PDF into single-page files

Append each source page to a new document and write that document separately. The output filenames start at 1 for readers, even though `get_page()` uses a zero-based index.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/11/ipynb/snippet_11_12.ipynb)

```python3
# snippet_11_12.ipynb
from borb.pdf import Document, Page, Paragraph, PDF, SingleColumnLayout

sample = Document()
for text in ("Cover", "Inventory details"):
    page = Page()
    sample.append_page(page)
    SingleColumnLayout(page).append_layout_element(Paragraph(text))
PDF.write(what=sample, where_to="11-12-input.pdf")

source = PDF.read("11-12-input.pdf")
for index in range(source.get_number_of_pages()):
    output = Document()
    output.append_page(source.get_page(index))
    PDF.write(what=output, where_to=f"11-12-page-{index + 1}.pdf")
```

This writes `11-12-page-1.pdf` and `11-12-page-2.pdf`.
