# 12. Add-ons

![Illustration of completing a form](img/undraw_fill_the_blank.png)

Add-ons are distributed separately from the core `borb` package. This chapter
shows where each add-on fits, and gives two examples you can run using only core
`borb`.

Install the core package using the [book setup instructions](../README.md).
The examples that import an add-on require the corresponding wheel and any
license required for it. The [borb website](https://borbpdf.com/)
describes the products, and the [shop](https://borbpdf.com/shop.html) lists
availability. The wheels are not included in this repository. Do not expect
`pip install --upgrade borb` or opening a notebook to install them.

If you already have a wheel, install it in the Python environment that runs the
example, using the Python and core `borb` versions specified for that wheel.
The licensed examples below illustrate the API used by this chapter; they have
not been verified against a distributed wheel. The core-only examples require
no add-on or external files.

## Find and replace

`borb_find_replace` is intended for replacing text in an existing PDF. A PDF
is not a word-processing document: changing a short value does not reflow the
surrounding paragraph. Check that the replacement fits its original space.

If you still have the source data, change it there and generate a new PDF.
The example below takes that route. It does not modify an existing PDF.

### Regenerate a PDF after editing its source

[Notebook](ipynb/snippet_12_01.ipynb)

```python
# snippet_12_01.ipynb
from pathlib import Path

from borb.pdf import Document, GetText, Page, Paragraph, PDF, Pipeline, SingleColumnLayout, Source

source_text = "Delivery date: 18 May"
updated_text = source_text.replace("18 May", "20 May", 1)

document = Document()
page = Page()
document.append_page(page)
SingleColumnLayout(page=page).append_layout_element(Paragraph(updated_text))

output = Path("delivery-notice.pdf")
PDF.write(what=document, where_to=output)
text_by_page = Pipeline([Source(), GetText()]).process(PDF.read(where_from=output))
assert "Delivery date: 20 May" in text_by_page[0]
print(f"Wrote {output}")
```

## Convert Markdown to PDF

`borb_markdown_to_pdf` takes Markdown source and returns a `Document` that
you can save with `PDF.write`. Use the first example for a short report. Use
the second to check how the installed add-on renders a table and fenced code.

Both examples require the Markdown add-on wheel.

### Convert a short Markdown document

[Notebook](ipynb/snippet_12_02.ipynb)

```python
# snippet_12_02.ipynb
from pathlib import Path

from borb.pdf import PDF
from borb_markdown_to_pdf.pdf.visitor.markdown import Markdown

markdown = """# Release notes

This release adds **two views** to the dashboard.

- Weekly summary
- Activity by project
"""

PDF.write(what=Markdown.to_pdf(markdown), where_to=Path("release-notes.pdf"))
```

### Convert Markdown with a table and a code block

[Notebook](ipynb/snippet_12_03.ipynb)

````python
# snippet_12_03.ipynb
from pathlib import Path

from borb.pdf import PDF
from borb_markdown_to_pdf.pdf.visitor.markdown import Markdown

markdown = """# Project status

| Project | Status |
|---------|--------|
| Atlas   | Ready  |
| Willow  | Review |

## Verify the report

```python
print("Report ready")
```
"""

PDF.write(what=Markdown.to_pdf(markdown), where_to=Path("project-status.pdf"))
````

## Recognize text in a scanned PDF

An image can show text without containing selectable text. `borb_ocr` adds
an OCR step to a toolkit pipeline. This example creates its own image, embeds
it, and then prints the text recognized on page one. It requires the OCR wheel,
Pillow 10.1 or later for the font-size argument, and a local Tesseract
installation with English language data. Follow the wheel's instructions for
the Python OCR dependencies.

### Recognize text in a generated image

[Notebook](ipynb/snippet_12_04.ipynb)

```python
# snippet_12_04.ipynb
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from borb.pdf import Document, GetText, Image as PDFImage, Page, PDF, Pipeline, SingleColumnLayout, Source
from borb_ocr.pdf.toolkit.pipe.apply_ocr import ApplyOCR

image = Image.new("RGB", (380, 100), "white")
font = ImageFont.load_default(size=38)
ImageDraw.Draw(image).text((20, 20), "Hello World", font=font, fill="black")

document = Document()
page = Page()
document.append_page(page)
SingleColumnLayout(page=page).append_layout_element(PDFImage(image))

input_pdf = Path("image-only.pdf")
PDF.write(what=document, where_to=input_pdf)

text_by_page = Pipeline([Source(), ApplyOCR(), GetText()]).process(
    PDF.read(where_from=input_pdf)
)
print(text_by_page.get(0, "No text recognized."))
```

## Redact content

A rectangle drawn over text only covers it visually. Redaction marks the
content to remove and applies those marks to the document. These two examples
require the redaction wheel. The first targets a known area in page
coordinates; the second targets an invented reference number using a regular
expression.

Review the output before sharing it. Check the visible page and try selecting
and extracting the text. A text check alone does not establish that an
arbitrary PDF is safe to share: metadata, annotations and attachments may
contain separate copies of the information.

### Apply a redaction annotation to a known area

[Notebook](ipynb/snippet_12_05.ipynb)

```python
# snippet_12_05.ipynb
from pathlib import Path

from borb.pdf import Document, Page, Paragraph, PDF, Pipeline, Source
from borb_redact.pdf.layout_element.annotation.redaction_annotation import RedactionAnnotation
from borb_redact.pdf.toolkit.sink.apply_redaction_annotations import ApplyRedactionAnnotations

document = Document()
page = Page()
document.append_page(page)

_, height = page.get_size()
area = (40, height - 90, 300, 30)
Paragraph("Internal reference: DEMO-1234").paint(available_space=area, page=page)
RedactionAnnotation().paint(available_space=area, page=page)

Pipeline([Source(), ApplyRedactionAnnotations(remove_applied_redact_annotations=True)]).process(document)
PDF.write(what=document, where_to=Path("redacted-region.pdf"))
```

### Mark and apply redactions based on a pattern

[Notebook](ipynb/snippet_12_06.ipynb)

```python
# snippet_12_06.ipynb
from pathlib import Path

from borb.pdf import Document, Page, Paragraph, PDF, Pipeline, SingleColumnLayout, Source
from borb_redact.pdf.toolkit.pipe.redact_regex import RedactRegex
from borb_redact.pdf.toolkit.sink.apply_redaction_annotations import ApplyRedactionAnnotations

document = Document()
page = Page()
document.append_page(page)
layout = SingleColumnLayout(page=page)
layout.append_layout_element(Paragraph("Delivery confirmed"))
layout.append_layout_element(Paragraph("Internal reference: DEMO-1234"))

Pipeline(
    [Source(), RedactRegex(r"\bDEMO-[0-9]{4}\b"), ApplyRedactionAnnotations(remove_applied_redact_annotations=True)]
).process(document)
PDF.write(what=document, where_to=Path("redacted-match.pdf"))
```

If you own the data before layout, another option is to build a separate
public PDF from the fields you have approved for sharing. This example needs
only core `borb`. It never adds the internal reference to the document.
This is not a way to redact an existing PDF.

### Build a public PDF from approved source fields

[Notebook](ipynb/snippet_12_07.ipynb)

```python
# snippet_12_07.ipynb
from pathlib import Path

from borb.pdf import Document, GetText, Page, Paragraph, PDF, Pipeline, SingleColumnLayout, Source

record = {
    "summary": "Delivery confirmed",
    "internal_reference": "DEMO-1234",
}
public_text = record["summary"]

document = Document()
page = Page()
document.append_page(page)
SingleColumnLayout(page=page).append_layout_element(Paragraph(public_text))

output = Path("public-notice.pdf")
PDF.write(what=document, where_to=output)
text_by_page = Pipeline([Source(), GetText()]).process(PDF.read(where_from=output))
assert public_text in text_by_page[0]
assert record["internal_reference"] not in text_by_page[0]
print(f"Wrote {output}")
```
