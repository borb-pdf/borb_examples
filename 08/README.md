# 8. Advanced `PageLayout`

![](img/undraw_grid_design.png)

Use a page layout to flow content across pages or columns. Paint an element directly if it needs to sit at a specific point on the page.

## 8.1 Using `SingleColumnLayout`

`SingleColumnLayout` places each element below the previous one, inside the page margins. If an element doesn't fit in the remaining space, the layout tries the next page. Start with a page that already belongs to a document so the layout has somewhere to add pages.

```python
# snippet_08_01.ipynb
from borb.pdf import Document, Lipsum, Page, PageLayout, Paragraph, PDF, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a few Paragraphs
for _ in range(0, 20):
  l.append_layout_element(Paragraph(Lipsum.generate_lorem_ipsum(512)))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/08/ipynb/snippet_08_01.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Text flowing from one page to the next](img/snippet_08_01.png)

Call `next_page()` to start a new page before the current one is full.

```python
# snippet_08_02.ipynb
from borb.pdf import Document, Lipsum, Page, PageLayout, Paragraph, PDF, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a few Paragraphs
for _ in range(0, 2):
  l.append_layout_element(Paragraph(Lipsum.generate_lorem_ipsum(512)))

# Switch to the next Page
l.next_page()

# Add a few Paragraphs
for _ in range(0, 2):
  l.append_layout_element(Paragraph(Lipsum.generate_lorem_ipsum(512)))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/08/ipynb/snippet_08_02.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Paragraphs separated by an explicit page break](img/snippet_08_02.png)

`horizontal_alignment` uses the width inside the page margins. In this example, `RIGHT` aligns the paragraph with the right edge of that area.

```python
# snippet_08_03.ipynb
from borb.pdf import Document, LayoutElement, Page, PageLayout, Paragraph, PDF, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Paragraph
l.append_layout_element(Paragraph('Hello World', horizontal_alignment=LayoutElement.HorizontalAlignment.RIGHT))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/08/ipynb/snippet_08_03.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Paragraph aligned against the right margin](img/snippet_08_03.png)

`vertical_alignment` uses the space that remains when the element is placed. For example, `MIDDLE` does not mean the middle of the whole page once earlier elements occupy the top.

```python
# snippet_08_04.ipynb
from borb.pdf import Document, LayoutElement, Page, PageLayout, Paragraph, PDF, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a few Paragraphs
for _ in range(0, 3):
  l.append_layout_element(Paragraph('Hello World', vertical_alignment=LayoutElement.VerticalAlignment.MIDDLE))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/08/ipynb/snippet_08_04.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Paragraphs centered in their remaining vertical space](img/snippet_08_04.png)

## 8.2 Using `MultiColumnLayout`

`MultiColumnLayout` fills the current column first, then moves to the next one. It adds a page only after the last column runs out of space.

```python
# snippet_08_05.ipynb
from borb.pdf import Document, Lipsum, MultiColumnLayout, Page, PageLayout, Paragraph, PDF

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = MultiColumnLayout(p)

# Add a few Paragraphs
for _ in range(0, 20):
  l.append_layout_element(Paragraph(Lipsum.generate_lorem_ipsum(256)))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/08/ipynb/snippet_08_05.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Text flowing between columns](img/snippet_08_05.png)

Call `next_column()` to start the next column early.

```python
# snippet_08_06.ipynb
from borb.pdf import Document, Lipsum, MultiColumnLayout, Page, PageLayout, Paragraph, PDF

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = MultiColumnLayout(p)

# Add a few Paragraphs
for _ in range(0, 2):
  l.append_layout_element(Paragraph(Lipsum.generate_lorem_ipsum(256)))

# Skip to the next column
l.next_column()

# Add a few Paragraphs
for _ in range(0, 20):
  l.append_layout_element(Paragraph(Lipsum.generate_lorem_ipsum(256)))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/08/ipynb/snippet_08_06.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Text moved into the next column](img/snippet_08_06.png)

Call `next_page()` to skip the remaining columns.

```python
# snippet_08_07.ipynb
from borb.pdf import Document, Lipsum, MultiColumnLayout, Page, PageLayout, Paragraph, PDF

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = MultiColumnLayout(p)

# Add a few Paragraphs
for _ in range(0, 2):
  l.append_layout_element(Paragraph(Lipsum.generate_lorem_ipsum(256)))

# Skip to the next column
l.next_page()

# Add a few Paragraphs
for _ in range(0, 20):
  l.append_layout_element(Paragraph(Lipsum.generate_lorem_ipsum(256)))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/08/ipynb/snippet_08_07.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Text moved onto the next page](img/snippet_08_07.png)

## 8.3 Placing `LayoutElement` objects manually

Call `paint()` with an `(x, y, width, height)` rectangle in PDF points. The `x` and `y` coordinates mark the rectangle's lower-left corner. In this example, each edge is inset by one tenth of the page dimension.

```python
# snippet_08_08.ipynb
from borb.pdf import Document, Page, Paragraph, PDF

# Create a new Document
d: Document = Document()

# Create and add a new Page
p: Page = Page()
d.append_page(p)

# Useful constant(s)
x: int = p.get_size()[0] // 10
y: int = p.get_size()[1] // 10
w: int = p.get_size()[0] - 2 * (p.get_size()[0] // 10)
h: int = p.get_size()[1] - 2 * (p.get_size()[1] // 10)

# Add a Paragraph
Paragraph(
  "Lorem ipsum dolor sit amet, consectetur adipiscing elit, "
  "sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. "
  "Ut enim "
  "ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. "
  "Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. "
  "Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum."
).paint(
  available_space=(x, y, w, h),
  page=p,
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/08/ipynb/snippet_08_08.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Paragraph painted inside an explicit rectangle](img/snippet_08_08.png)

You can use direct painting and a page layout on the same page, but the layout doesn't reserve space for elements you paint directly. Keep the two areas separate if the elements must not overlap.

## 8.4 Recap

- **Understanding `PageLayout`**:
  - `PageLayout` is the superclass for managing content placement on a `Page`.
  - Different layouts provide flexibility in structuring content effectively.

- **Working with `SingleColumnLayout`**:
  - Places content in a single column while respecting page margins.
  - Automatically creates a new `Page` when space runs out.
  - Supports `next_page()` to manually force content onto a new `Page`.
  - Allows alignment control with `horizontal_alignment` and `vertical_alignment`.

- **Working with `MultiColumnLayout`**:
  - Organizes content into multiple columns instead of a single flow.
  - Fills all columns before adding a new `Page`.
  - Supports `next_column()` to move content to the next column manually.
  - `next_page()` forces content to start on a new `Page`.

- **Manually Placing `LayoutElement`**:
  - Provides full control over the exact position of elements using `paint()`.
  - A page layout does not reserve space for manually placed elements.

