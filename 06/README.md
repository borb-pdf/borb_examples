# 6. Working with lists and tables

![](img/undraw_to_do_list.png)

Use a list to group related items, or use a table to arrange them in rows and columns. Both can hold other layout elements, including paragraphs, images, and nested lists.

## 6.1 Working with `List`

Choose the list type by the labels you want: numbers, letters, Roman numerals, or bullets.

### 6.1.1 The `List` class hierarchy

```mermaid
graph TD
    LayoutElement
    List --> LayoutElement
    OrderedList --> List
    UnorderedList --> List
    ABCOrderedList --> OrderedList
    RomanNumeralOrderedList --> OrderedList

    %% Define classes
    classDef gray fill:#ccc,stroke:#999,stroke-width:1px;
    classDef highlight fill:#F1CD2E,stroke:#999,stroke-width:2px;

    %% Assign classes
    class LayoutElement highlight;
    class List,OrderedList,UnorderedList,ABCOrderedList,RomanNumeralOrderedList gray;
```

The classes share the same way to add items: call `append_layout_element()` on the list. Only the marker changes.

### 6.1.2 Using `OrderedList`

Use `OrderedList` for numbered steps or instructions. Add each `Paragraph` to the list in order, then add the list to the page layout.

```python
# snippet_06_01.ipynb
from borb.pdf import (
    Document,
    OrderedList,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
)

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a OrderedList
l.append_layout_element(
    OrderedList()
    .append_layout_element(Paragraph(text="Lorem"))
    .append_layout_element(Paragraph(text="Ipsum"))
    .append_layout_element(Paragraph(text="Dolor"))
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/06/ipynb/snippet_06_01.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Numbered list containing Lorem, Ipsum, and Dolor](img/snippet_06_01.png)

### 6.1.3 Using `ABCOrderedList`

Use `ABCOrderedList` when you want lettered items instead of numbered ones.

```python
# snippet_06_02.ipynb
from borb.pdf import (
    ABCOrderedList,
    Document,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
)

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a ABCOrderedList
l.append_layout_element(
    ABCOrderedList()
    .append_layout_element(Paragraph(text="Lorem"))
    .append_layout_element(Paragraph(text="Ipsum"))
    .append_layout_element(Paragraph(text="Dolor"))
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/06/ipynb/snippet_06_02.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Lettered list containing Lorem, Ipsum, and Dolor](img/snippet_06_02.png)

### 6.1.4 Using `RomanNumeralOrderedList`

Use `RomanNumeralOrderedList` for Roman-numeral labels, such as I, II, and III.

```python
# snippet_06_03.ipynb
from borb.pdf import (
    Document,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    RomanNumeralOrderedList,
    SingleColumnLayout,
)

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a RomanNumeralOrderedList
l.append_layout_element(
    RomanNumeralOrderedList()
    .append_layout_element(Paragraph(text="Lorem"))
    .append_layout_element(Paragraph(text="Ipsum"))
    .append_layout_element(Paragraph(text="Dolor"))
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/06/ipynb/snippet_06_03.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Roman-numbered list with three items](img/snippet_06_03.png)

### 6.1.5 Using `UnorderedList`

Use `UnorderedList` when the items don't need to be read in sequence.

```python
# snippet_06_04.ipynb
from borb.pdf import (
    Document,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
    UnorderedList,
)

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = UnorderedList(p)

# Add a RomanNumeralUnorderedList
l.append_layout_element(
    UnorderedList()
    .append_layout_element(Paragraph(text="Lorem"))
    .append_layout_element(Paragraph(text="Ipsum"))
    .append_layout_element(Paragraph(text="Dolor"))
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/06/ipynb/snippet_06_04.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Bullet list with three items](img/snippet_06_04.png)

### 6.1.6 Nesting a `List` inside another `List`

Add another `List` as an item to nest it. This example nests an `OrderedList`; you can also mix numbering and bullets.

```python
# snippet_06_05.ipynb
from borb.pdf import (
    Document,
    OrderedList,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
)

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a OrderedList
l.append_layout_element(
    OrderedList()
    .append_layout_element(
        OrderedList()
        .append_layout_element(Paragraph(text="Lorem"))
        .append_layout_element(Paragraph(text="Ipsum"))
        .append_layout_element(Paragraph(text="Dolor"))
    )
    .append_layout_element(Paragraph(text="Ipsum"))
    .append_layout_element(Paragraph(text="Dolor"))
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/06/ipynb/snippet_06_05.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![A numbered list with an indented sublist](img/snippet_06_05.png)

## 6.2 Working with `Table`

Choose fixed columns when the grid should fill its container, or flexible columns when the contents should determine the widths.

### 6.2.1 The `Table` class hierarchy

```mermaid
graph TD
    LayoutElement
    Table --> LayoutElement
    FixedColumnWidthTable --> Table
    FlexibleColumnWidthTable --> Table

    %% Define classes
    classDef gray fill:#ccc,stroke:#999,stroke-width:1px;
    classDef highlight fill:#F1CD2E,stroke:#999,stroke-width:2px;

    %% Assign classes
    class LayoutElement highlight;
    class Table,FixedColumnWidthTable,FlexibleColumnWidthTable gray;

```

Both table classes use `TableCell` to hold each item. They differ in how they choose the width of each column.

### 6.2.2 Using `FixedColumnWidthTable`

Use `FixedColumnWidthTable` to divide the available width evenly. Pass the number of columns and rows, then append the cells in order. Row heights depend on their contents.

```python
# snippet_06_06.ipynb
from borb.pdf import (
    Document,
    FixedColumnWidthTable,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
)

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a FixedColumnWidthTable
l.append_layout_element(
    FixedColumnWidthTable(number_of_columns=2, number_of_rows=3)
    .append_layout_element(Paragraph("Lorem"))
    .append_layout_element(Paragraph("Ipsum"))
    .append_layout_element(Paragraph("Dolor"))
    .append_layout_element(Paragraph("Sit"))
    .append_layout_element(Paragraph("Amet"))
    .append_layout_element(Paragraph("Consectetur"))
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/06/ipynb/snippet_06_06.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Table with equally sized columns](img/snippet_06_06.png)

### 6.2.3 `FlexibleColumnWidthTable`

Use `FlexibleColumnWidthTable` to let the table size columns to fit their contents. It uses the same row, column, and append interface as the fixed-width table.

```python
# snippet_06_07.ipynb
from borb.pdf import (
    Document,
    FlexibleColumnWidthTable,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
)

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a FlexibleColumnWidthTable
l.append_layout_element(
    FlexibleColumnWidthTable(number_of_columns=2, number_of_rows=3)
    .append_layout_element(Paragraph("Lorem"))
    .append_layout_element(Paragraph("Ipsum"))
    .append_layout_element(Paragraph("Dolor"))
    .append_layout_element(Paragraph("Sit"))
    .append_layout_element(Paragraph("Amet"))
    .append_layout_element(Paragraph("Consectetur"))
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/06/ipynb/snippet_06_07.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Table with columns sized to their contents](img/snippet_06_07.png)

### 6.2.4 Useful Methods on `Table`

Use these methods on either table type:

- `no_borders()`: remove all borders.
- `no_external_borders()`: remove the outer edges.
- `no_internal_borders()`: remove borders between cells.
- `set_padding_on_all_cells()`: apply the same padding to every cell.
- `striped()`: alternate row background colors.

```python
# snippet_06_08.ipynb
from borb.pdf import (
    Document,
    FlexibleColumnWidthTable,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
)

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a FlexibleColumnWidthTable
l.append_layout_element(
    FlexibleColumnWidthTable(number_of_columns=2, number_of_rows=3)
    .append_layout_element(Paragraph("Lorem"))
    .append_layout_element(Paragraph("Ipsum"))
    .append_layout_element(Paragraph("Dolor"))
    .append_layout_element(Paragraph("Sit"))
    .append_layout_element(Paragraph("Amet"))
    .append_layout_element(Paragraph("Consectetur"))
    .set_padding_on_all_cells(
        padding_bottom=5, padding_left=5, padding_right=5, padding_top=5
    )
    .no_borders()
    .striped()
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/06/ipynb/snippet_06_08.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Striped table with padded cells](img/snippet_06_08.png)

### 6.2.5 Going Low-Level with `TableCell`

A table wraps each appended layout element in a `TableCell` unless you supply one yourself. Pass a `TableCell` explicitly when you need custom padding, margins, borders, or a `row_span` or `column_span`. Here, the first cell spans both columns.

```python
# snippet_06_09.ipynb
from borb.pdf import (
    Document,
    FlexibleColumnWidthTable,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
    Table,
)

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a FlexibleColumnWidthTable
l.append_layout_element(
    FlexibleColumnWidthTable(number_of_columns=2, number_of_rows=3)
    .append_layout_element(Table.TableCell(Paragraph("Lorem Ipsum"), column_span=2))
    .append_layout_element(Paragraph("Dolor"))
    .append_layout_element(Paragraph("Sit"))
    .append_layout_element(Paragraph("Amet"))
    .append_layout_element(Paragraph("Consectetur"))
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/06/ipynb/snippet_06_09.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Two-column table with a header spanning both columns](img/snippet_06_09.png)

### 6.2.6 Adding other content

A cell can hold an image as well as text. This example uses a three-column table to display paintings from WikiArt alongside their titles and artists. Install the `image` extra and make sure you have internet access.

```python
# snippet_06_10.ipynb
from borb.pdf import (
    Document,
    FlexibleColumnWidthTable,
    Image,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
    Standard14Fonts
)

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a FlexibleColumnWidthTable
l.append_layout_element(
    FlexibleColumnWidthTable(number_of_columns=3, number_of_rows=3)
    .append_layout_element(Paragraph("Painting", font=Standard14Fonts.get("Helvetica-Bold")))
    .append_layout_element(Paragraph("Title", font=Standard14Fonts.get("Helvetica-Bold")))
    .append_layout_element(Paragraph("Artist", font=Standard14Fonts.get("Helvetica-Bold")))
    .append_layout_element(Image('https://uploads2.wikiart.org/images/katsushika-hokusai/hydrangea-and-swallow.jpg!Large.jpg', size=(200, 200)))
    .append_layout_element(Paragraph("Hydrangea and Swallow"))
    .append_layout_element(Paragraph("Katsushika Hokusai"))
    .append_layout_element(Image('https://uploads4.wikiart.org/images/shotei-takahashi/peony-and-paddy-birds-1926.jpg', size=(200, 200)))
    .append_layout_element(Paragraph("Peony and Paddy Birds"))
    .append_layout_element(Paragraph("Shotei Takahashi"))
    .set_padding_on_all_cells(padding_bottom=4, padding_left=4, padding_right=4, padding_top=4)
    .no_external_borders()
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")
```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/06/ipynb/snippet_06_10.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Three-column table with paintings, titles, and artists](img/snippet_06_10.png)

---

## 6.3 Recap

- **Working with `List`**:
    - `OrderedList`: Create a numbered list (1, 2, 3, ...).
    - `ABCOrderedList`: Create an alphabetically ordered list (A, B, C, ...).
    - `RomanNumeralOrderedList`: Create a list numbered with Roman numerals (I, II, III, ...).
    - `UnorderedList`: Create a bullet-pointed list without specific ordering.
- **Nesting lists**: Place one `List` inside another to create hierarchical structures.
- **Working with `Table`**:
    - `FixedColumnWidthTable`: Create a table that occupies the full width of its container with equal column widths.
    - `FlexibleColumnWidthTable`: Create a table where column widths adjust dynamically based on their content.
- **Useful methods on `Table`**:
    - `no_borders()`: Remove all borders from the table.
    - `no_external_borders()`: Remove borders from the outer edges of the table.
    - `no_internal_borders()`: Remove borders between the internal cells of the table.
    - `set_padding_on_all_cells(padding)`: Apply consistent padding to all cells in the table.
    - `striped()`: Alternate the background color of table rows for a striped effect.
- **`TableCell`**: Customize individual table cells with properties like `row_span`, `column_span`, padding, and borders.


