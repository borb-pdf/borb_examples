# 10. Building complete documents

![Illustration of opening a package](img/undraw_gift.png)

## 10.0 Creating an invoice

Start with a blank PDF and a single-column layout. Each step adds one part of the invoice. The steps that draw a logo need the image extra: `python -m pip install "borb[image]"`.

```python
# snippet_10_01.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, SingleColumnLayout

doc: Document = Document()

page: Page = Page()
doc.append_page(page)

layout: PageLayout = SingleColumnLayout(page)

PDF.write(what=doc, where_to="output.pdf")

```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/10/ipynb/snippet_10_01.ipynb)


![Empty A4 invoice page](img/snippet_10_01.png)

Add the company logo as an `Image`. This example draws a placeholder so you can run it without downloading a file.

```python
# snippet_10_02.ipynb
from PIL import Image as PillowImage, ImageDraw

from borb.pdf import Document, Image, Page, PageLayout, PDF, SingleColumnLayout

doc: Document = Document()

page: Page = Page()
doc.append_page(page)

layout: PageLayout = SingleColumnLayout(page)

# Draw a placeholder company logo.
logo = PillowImage.new("RGB", (64, 64), "#145b73")
ImageDraw.Draw(logo).text((13, 27), "ACME", fill="white")
layout.append_layout_element(
    Image(
        logo,
        size=(64, 64),
    )
)

PDF.write(what=doc, where_to="output.pdf")

```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/10/ipynb/snippet_10_02.ipynb)

![Invoice page with a company logo](img/snippet_10_02.png)

The next section of our invoice is the header, which typically contains essential details such as:

- Invoice number
- Due date
- Company address (including name and multiple address lines)

A `FixedColumnWidthTable` is a great way to organize this information neatly:

```python
# snippet_10_03.ipynb
from PIL import Image as PillowImage, ImageDraw

from borb.pdf import (
    Document,
    FixedColumnWidthTable,
    Image,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
)

doc: Document = Document()

page: Page = Page()
doc.append_page(page)

layout: PageLayout = SingleColumnLayout(page)

# Draw a placeholder company logo.
logo = PillowImage.new("RGB", (64, 64), "#145b73")
ImageDraw.Draw(logo).text((13, 27), "ACME", fill="white")
layout.append_layout_element(
    Image(
        logo,
        size=(64, 64),
    )
)

# add invoice header
layout.append_layout_element(
    FixedColumnWidthTable(number_of_rows=5, number_of_columns=2)
    .append_layout_element(Paragraph("[Street Address]"))
    .append_layout_element(Paragraph("Date: 01/01/1970"))
    .append_layout_element(Paragraph("[City, State, ZIP Code]"))
    .append_layout_element(Paragraph("Invoice Nr: 00001"))
    .append_layout_element(Paragraph("[Phone]"))
    .append_layout_element(Paragraph("Due Date: 01/01/1970"))
    .append_layout_element(Paragraph("[Email]"))
    .append_layout_element(Paragraph(""))
    .append_layout_element(Paragraph("[Company Website]"))
    .append_layout_element(Paragraph(""))
)

PDF.write(what=doc, where_to="output.pdf")

```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/10/ipynb/snippet_10_03.ipynb)

![Invoice logo and heading with date and address](img/snippet_10_03.png)

The next section contains details about the recipient and shipping information. Again, a `FixedColumnWidthTable` simplifies the process by ensuring a well-aligned layout.

```python
# snippet_10_04.ipynb
from PIL import Image as PillowImage, ImageDraw

from borb.pdf import (
    Document,
    FixedColumnWidthTable,
    Image,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
)

doc: Document = Document()

page: Page = Page()
doc.append_page(page)

layout: PageLayout = SingleColumnLayout(page)

# Draw a placeholder company logo.
logo = PillowImage.new("RGB", (64, 64), "#145b73")
ImageDraw.Draw(logo).text((13, 27), "ACME", fill="white")
layout.append_layout_element(
    Image(
        logo,
        size=(64, 64),
    )
)

# add invoice header
layout.append_layout_element(
    FixedColumnWidthTable(number_of_rows=5, number_of_columns=2)
    .append_layout_element(Paragraph("[Street Address]"))
    .append_layout_element(Paragraph("Date: 01/01/1970"))
    .append_layout_element(Paragraph("[City, State, ZIP Code]"))
    .append_layout_element(Paragraph("Invoice Nr: 00001"))
    .append_layout_element(Paragraph("[Phone]"))
    .append_layout_element(Paragraph("Due Date: 01/01/1970"))
    .append_layout_element(Paragraph("[Email]"))
    .append_layout_element(Paragraph(""))
    .append_layout_element(Paragraph("[Company Website]"))
    .append_layout_element(Paragraph(""))
)

# add bill to / ship to
layout.append_layout_element(
    FixedColumnWidthTable(number_of_rows=5, number_of_columns=2)
    .append_layout_element(Paragraph("BILL TO"))
    .append_layout_element(Paragraph("SHIP TO"))
    .append_layout_element(Paragraph("[Recipient Name]"))
    .append_layout_element(Paragraph("[Recipient Name]"))
    .append_layout_element(Paragraph("[Street Address]"))
    .append_layout_element(Paragraph("[Street Address]"))
    .append_layout_element(Paragraph("[City, State, ZIP Code]"))
    .append_layout_element(Paragraph("[City, State, ZIP Code]"))
    .append_layout_element(Paragraph("[Phone]"))
    .append_layout_element(Paragraph("[Phone]"))
)

PDF.write(what=doc, where_to="output.pdf")

```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/10/ipynb/snippet_10_04.ipynb)

![Invoice heading with billing and shipping addresses](img/snippet_10_04.png)

Add the line items in a four-column table: description, unit price, quantity and line total.
Again we're going to use a `FixedColumnWidthTable`:

```python
# snippet_10_05.ipynb
from PIL import Image as PillowImage, ImageDraw

from borb.pdf import (
    Document,
    FixedColumnWidthTable,
    Image,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
)

doc: Document = Document()

page: Page = Page()
doc.append_page(page)

layout: PageLayout = SingleColumnLayout(page)

# Draw a placeholder company logo.
logo = PillowImage.new("RGB", (64, 64), "#145b73")
ImageDraw.Draw(logo).text((13, 27), "ACME", fill="white")
layout.append_layout_element(
    Image(
        logo,
        size=(64, 64),
    )
)

# add invoice header
layout.append_layout_element(
    FixedColumnWidthTable(number_of_rows=5, number_of_columns=2)
    .append_layout_element(Paragraph("[Street Address]"))
    .append_layout_element(Paragraph("Date: 01/01/1970"))
    .append_layout_element(Paragraph("[City, State, ZIP Code]"))
    .append_layout_element(Paragraph("Invoice Nr: 00001"))
    .append_layout_element(Paragraph("[Phone]"))
    .append_layout_element(Paragraph("Due Date: 01/01/1970"))
    .append_layout_element(Paragraph("[Email]"))
    .append_layout_element(Paragraph(""))
    .append_layout_element(Paragraph("[Company Website]"))
    .append_layout_element(Paragraph(""))
)

# add bill to / ship to
layout.append_layout_element(
    FixedColumnWidthTable(number_of_rows=5, number_of_columns=2)
    .append_layout_element(Paragraph("BILL TO"))
    .append_layout_element(Paragraph("SHIP TO"))
    .append_layout_element(Paragraph("[Recipient Name]"))
    .append_layout_element(Paragraph("[Recipient Name]"))
    .append_layout_element(Paragraph("[Street Address]"))
    .append_layout_element(Paragraph("[Street Address]"))
    .append_layout_element(Paragraph("[City, State, ZIP Code]"))
    .append_layout_element(Paragraph("[City, State, ZIP Code]"))
    .append_layout_element(Paragraph("[Phone]"))
    .append_layout_element(Paragraph("[Phone]"))
)

# add items
layout.append_layout_element(
    FixedColumnWidthTable(
        number_of_rows=3, number_of_columns=4, column_widths=[2, 1, 1, 1]
    )
    .append_layout_element(Paragraph("Description"))
    .append_layout_element(Paragraph("Price"))
    .append_layout_element(Paragraph("Quantity"))
    .append_layout_element(Paragraph("Total"))
    .append_layout_element(Paragraph("Mechanical Keyboard"))
    .append_layout_element(Paragraph("100"))
    .append_layout_element(Paragraph("3"))
    .append_layout_element(Paragraph("300"))
    .append_layout_element(Paragraph("USB-C Docking Station"))
    .append_layout_element(Paragraph("150"))
    .append_layout_element(Paragraph("1"))
    .append_layout_element(Paragraph("150"))
)

PDF.write(what=doc, where_to="output.pdf")

```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/10/ipynb/snippet_10_05.ipynb)

![Invoice with two line items and their prices](img/snippet_10_05.png)

Finally, we want to add the terms and conditions at the bottom of the invoice.

```python
# snippet_10_06.ipynb
from PIL import Image as PillowImage, ImageDraw

from borb.pdf import (
    Document,
    FixedColumnWidthTable,
    Image,
    LayoutElement,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
)

doc: Document = Document()

page: Page = Page()
doc.append_page(page)

layout: PageLayout = SingleColumnLayout(page)

# Draw a placeholder company logo.
logo = PillowImage.new("RGB", (64, 64), "#145b73")
ImageDraw.Draw(logo).text((13, 27), "ACME", fill="white")
layout.append_layout_element(
    Image(
        logo,
        size=(64, 64),
    )
)

# add invoice header
layout.append_layout_element(
    FixedColumnWidthTable(number_of_rows=5, number_of_columns=2)
    .append_layout_element(Paragraph("[Street Address]"))
    .append_layout_element(Paragraph("Date: 01/01/1970"))
    .append_layout_element(Paragraph("[City, State, ZIP Code]"))
    .append_layout_element(Paragraph("Invoice Nr: 00001"))
    .append_layout_element(Paragraph("[Phone]"))
    .append_layout_element(Paragraph("Due Date: 01/01/1970"))
    .append_layout_element(Paragraph("[Email]"))
    .append_layout_element(Paragraph(""))
    .append_layout_element(Paragraph("[Company Website]"))
    .append_layout_element(Paragraph(""))
)

# add bill to / ship to
layout.append_layout_element(
    FixedColumnWidthTable(number_of_rows=5, number_of_columns=2)
    .append_layout_element(Paragraph("BILL TO"))
    .append_layout_element(Paragraph("SHIP TO"))
    .append_layout_element(Paragraph("[Recipient Name]"))
    .append_layout_element(Paragraph("[Recipient Name]"))
    .append_layout_element(Paragraph("[Street Address]"))
    .append_layout_element(Paragraph("[Street Address]"))
    .append_layout_element(Paragraph("[City, State, ZIP Code]"))
    .append_layout_element(Paragraph("[City, State, ZIP Code]"))
    .append_layout_element(Paragraph("[Phone]"))
    .append_layout_element(Paragraph("[Phone]"))
)

# add items
layout.append_layout_element(
    FixedColumnWidthTable(
        number_of_rows=3, number_of_columns=4, column_widths=[2, 1, 1, 1]
    )
    .append_layout_element(Paragraph("Description"))
    .append_layout_element(Paragraph("Price"))
    .append_layout_element(Paragraph("Quantity"))
    .append_layout_element(Paragraph("Total"))
    .append_layout_element(Paragraph("Mechanical Keyboard"))
    .append_layout_element(Paragraph("100"))
    .append_layout_element(Paragraph("3"))
    .append_layout_element(Paragraph("300"))
    .append_layout_element(Paragraph("USB-C Docking Station"))
    .append_layout_element(Paragraph("150"))
    .append_layout_element(Paragraph("1"))
    .append_layout_element(Paragraph("150"))
)

# add terms and conditions
layout.append_layout_element(
    Paragraph(
        "Sample payment terms: Payment is due within 30 days of the invoice date.",
        horizontal_alignment=LayoutElement.HorizontalAlignment.LEFT,
        vertical_alignment=LayoutElement.VerticalAlignment.BOTTOM,
    )
)

PDF.write(what=doc, where_to="output.pdf")

```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/10/ipynb/snippet_10_06.ipynb)

![Invoice with a sample payment term below the line items](img/snippet_10_06.png)

Use type weight and background color to distinguish headings from the line items.
That should really tie everything together:

```python
# snippet_10_07.ipynb
from PIL import Image as PillowImage, ImageDraw

from borb.pdf import (
    Document,
    FixedColumnWidthTable,
    Image,
    LayoutElement,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
    Standard14Fonts,
    Table,
    X11Color,
)

doc: Document = Document()

page: Page = Page()
doc.append_page(page)

layout: PageLayout = SingleColumnLayout(page)

# Draw a placeholder company logo.
logo = PillowImage.new("RGB", (64, 64), "#145b73")
ImageDraw.Draw(logo).text((13, 27), "ACME", fill="white")
layout.append_layout_element(
    Image(
        logo,
        size=(64, 64),
    )
)

# add invoice header
layout.append_layout_element(
    FixedColumnWidthTable(number_of_rows=5, number_of_columns=2)
    .append_layout_element(Paragraph("[Street Address]"))
    .append_layout_element(Paragraph("Date: 01/01/1970"))
    .append_layout_element(Paragraph("[City, State, ZIP Code]"))
    .append_layout_element(Paragraph("Invoice Nr: 00001"))
    .append_layout_element(Paragraph("[Phone]"))
    .append_layout_element(Paragraph("Due Date: 01/01/1970"))
    .append_layout_element(Paragraph("[Email]"))
    .append_layout_element(Paragraph(""))
    .append_layout_element(Paragraph("[Company Website]"))
    .append_layout_element(Paragraph(""))
    .set_padding_on_all_cells(
        padding_bottom=2, padding_left=2, padding_right=2, padding_top=2
    )
    .no_borders()
)

# add bill to / ship to
layout.append_layout_element(
    FixedColumnWidthTable(number_of_rows=5, number_of_columns=2)
    .append_layout_element(
        Paragraph(
            "BILL TO",
            padding_bottom=4,
            padding_left=2,
            padding_right=2,
            padding_top=2,
            font=Standard14Fonts.get("Helvetica-Bold"),
            background_color=X11Color.BLACK,
            font_color=X11Color.WHITE,
        )
    )
    .append_layout_element(
        Paragraph(
            "SHIP TO",
            padding_bottom=4,
            padding_left=2,
            padding_right=2,
            padding_top=2,
            font=Standard14Fonts.get("Helvetica-Bold"),
            background_color=X11Color.BLACK,
            font_color=X11Color.WHITE,
        )
    )
    .append_layout_element(Paragraph("[Recipient Name]"))
    .append_layout_element(Paragraph("[Recipient Name]"))
    .append_layout_element(Paragraph("[Street Address]"))
    .append_layout_element(Paragraph("[Street Address]"))
    .append_layout_element(Paragraph("[City, State, ZIP Code]"))
    .append_layout_element(Paragraph("[City, State, ZIP Code]"))
    .append_layout_element(Paragraph("[Phone]"))
    .append_layout_element(Paragraph("[Phone]"))
    .set_padding_on_all_cells(
        padding_bottom=2, padding_left=2, padding_right=2, padding_top=2
    )
    .no_borders()
)

# add items
layout.append_layout_element(
    FixedColumnWidthTable(
        number_of_rows=3, number_of_columns=4, column_widths=[2, 1, 1, 1]
    )
    .append_layout_element(
        Table.TableCell(
            Paragraph(
                "DESCRIPTION",
                padding_bottom=4,
                padding_left=2,
                padding_right=2,
                padding_top=2,
                font=Standard14Fonts.get("Helvetica-Bold"),
                font_color=X11Color.WHITE,
            ),
            background_color=X11Color.BLACK,
        )
    )
    .append_layout_element(
        Table.TableCell(
            Paragraph(
                "PRICE",
                padding_bottom=4,
                padding_left=2,
                padding_right=2,
                padding_top=2,
                font=Standard14Fonts.get("Helvetica-Bold"),
                font_color=X11Color.WHITE,
            ),
            background_color=X11Color.BLACK,
        )
    )
    .append_layout_element(
        Table.TableCell(
            Paragraph(
                "QUANTITY",
                padding_bottom=4,
                padding_left=2,
                padding_right=2,
                padding_top=2,
                font=Standard14Fonts.get("Helvetica-Bold"),
                font_color=X11Color.WHITE,
            ),
            background_color=X11Color.BLACK,
        )
    )
    .append_layout_element(
        Table.TableCell(
            Paragraph(
                "TOTAL",
                padding_bottom=4,
                padding_left=2,
                padding_right=2,
                padding_top=2,
                font=Standard14Fonts.get("Helvetica-Bold"),
                font_color=X11Color.WHITE,
            ),
            background_color=X11Color.BLACK,
        )
    )
    .append_layout_element(Paragraph("Mechanical Keyboard"))
    .append_layout_element(Paragraph("100"))
    .append_layout_element(Paragraph("3"))
    .append_layout_element(Paragraph("300"))
    .append_layout_element(Paragraph("USB-C Docking Station"))
    .append_layout_element(Paragraph("150"))
    .append_layout_element(Paragraph("1"))
    .append_layout_element(Paragraph("150"))
    .no_borders()
)

# add terms and conditions
layout.append_layout_element(
    Paragraph(
        "Sample payment terms: Payment is due within 30 days of the invoice date.",
        font_size=5,
        font_color=X11Color.LIGHT_GRAY,
        text_alignment=LayoutElement.TextAlignment.JUSTIFIED,
        horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE,
        vertical_alignment=LayoutElement.VerticalAlignment.BOTTOM,
    )
)

PDF.write(what=doc, where_to="output.pdf")

```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/10/ipynb/snippet_10_07.ipynb)

![Finished invoice with styled table headings](img/snippet_10_07.png)

## 10.1 Creating a patient intake document

This example is going to focus heavily on `FormField` objects, and `Table` objects.
Start with a blank page. The next steps add a title, form fields and a table for emergency contacts. Use this as a form example, not as a ready-to-deploy medical intake process.

```python
# snippet_10_08.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, SingleColumnLayout

doc: Document = Document()

page: Page = Page()
doc.append_page(page)

layout: PageLayout = SingleColumnLayout(page)

PDF.write(what=doc, where_to='output.pdf')
```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/10/ipynb/snippet_10_08.ipynb)

![Empty A4 patient intake page](img/snippet_10_08.png)

Add a title to identify the form:

```python
# snippet_10_09.ipynb
from borb.pdf import (
    Document,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
    Standard14Fonts,
    X11Color,
)

doc: Document = Document()

page: Page = Page()
doc.append_page(page)

layout: PageLayout = SingleColumnLayout(page)

# add a title
layout.append_layout_element(
    Paragraph(
        "PATIENT INTAKE FORM",
        font=Standard14Fonts.get("Courier-Bold"),
        padding_bottom=4,
        padding_left=2,
        padding_right=2,
        padding_top=1,
        font_size=18,
        font_color=X11Color.WHITE,
        background_color=X11Color.RED,
    )
)

PDF.write(what=doc, where_to="output.pdf")

```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/10/ipynb/snippet_10_09.ipynb)

![Patient intake form title on a red banner](img/snippet_10_09.png)

Use text boxes for names and dropdowns for a fixed set of choices:

```python
# snippet_10_10.ipynb
from borb.pdf import (
    Document,
    DropDownList,
    FixedColumnWidthTable,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
    Standard14Fonts,
    TextBox,
    X11Color,
)

doc: Document = Document()

page: Page = Page()
doc.append_page(page)

layout: PageLayout = SingleColumnLayout(page)

# add a title
layout.append_layout_element(
    Paragraph(
        "PATIENT INTAKE FORM",
        font=Standard14Fonts.get("Courier-Bold"),
        padding_bottom=4,
        padding_left=2,
        padding_right=2,
        padding_top=1,
        font_size=18,
        font_color=X11Color.WHITE,
        background_color=X11Color.RED,
    )
)

# add some initial questions
layout.append_layout_element(
    FixedColumnWidthTable(number_of_rows=5, number_of_columns=2)
    .append_layout_element(Paragraph("First Name:"))
    .append_layout_element(TextBox())
    .append_layout_element(Paragraph("Last Name:"))
    .append_layout_element(TextBox())
    .append_layout_element(Paragraph("Age:"))
    .append_layout_element(DropDownList([f"{i}" for i in range(18, 100)]))
    .append_layout_element(Paragraph("Height:"))
    .append_layout_element(DropDownList([f"1m{i}" for i in range(50, 100)]))
    .append_layout_element(Paragraph("Weight:"))
    .append_layout_element(DropDownList([f"{i}kg" for i in range(50, 200)]))
    .set_padding_on_all_cells(
        padding_bottom=2, padding_left=2, padding_right=2, padding_top=2
    )
    .no_borders()
)

PDF.write(what=doc, where_to="output.pdf")

```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/10/ipynb/snippet_10_10.ipynb)

![Intake form with name and measurement fields](img/snippet_10_10.png)

Separate the insurance questions from the first group with a horizontal line:

```python
# snippet_10_11.ipynb
from borb.pdf import (
    Document,
    DropDownList,
    FixedColumnWidthTable,
    HorizontalBreak,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
    Standard14Fonts,
    Table,
    TextBox,
    X11Color,
)

doc: Document = Document()

page: Page = Page()
doc.append_page(page)

layout: PageLayout = SingleColumnLayout(page)

# add a title
layout.append_layout_element(
    Paragraph(
        "PATIENT INTAKE FORM",
        font=Standard14Fonts.get("Courier-Bold"),
        padding_bottom=4,
        padding_left=2,
        padding_right=2,
        padding_top=1,
        font_size=18,
        font_color=X11Color.WHITE,
        background_color=X11Color.RED,
    )
)

# add some initial questions
layout.append_layout_element(
    FixedColumnWidthTable(number_of_rows=5, number_of_columns=2)
    .append_layout_element(Paragraph("First Name:"))
    .append_layout_element(TextBox())
    .append_layout_element(Paragraph("Last Name:"))
    .append_layout_element(TextBox())
    .append_layout_element(Paragraph("Age:"))
    .append_layout_element(DropDownList([f"{i}" for i in range(18, 100)]))
    .append_layout_element(Paragraph("Height:"))
    .append_layout_element(DropDownList([f"1m{i}" for i in range(50, 100)]))
    .append_layout_element(Paragraph("Weight:"))
    .append_layout_element(DropDownList([f"{i}kg" for i in range(50, 200)]))
    .set_padding_on_all_cells(padding_bottom=2, padding_left=2, padding_right=2, padding_top=2)
    .no_borders()
)

# add horizontal rule
layout.append_layout_element(HorizontalBreak())

# add insurance information
layout.append_layout_element(
    FixedColumnWidthTable(number_of_rows=2, number_of_columns=6)
    .append_layout_element(Paragraph("Insurance Co.:"))
    .append_layout_element(TextBox())
    .append_layout_element(Paragraph("Policy Nr.:"))
    .append_layout_element(TextBox())
    .append_layout_element(Paragraph("Group Nr.:"))
    .append_layout_element(TextBox())
    .append_layout_element(Table.TableCell(Paragraph("Subscribers Name:"), column_span=2))
    .append_layout_element(Table.TableCell(TextBox(), column_span=2))
    .append_layout_element(Paragraph("SSN:"))    
    .append_layout_element(TextBox())
    .set_padding_on_all_cells(padding_bottom=2, padding_left=2, padding_right=2, padding_top=2)    
    .no_borders()
)

PDF.write(what=doc, where_to="output.pdf")

```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/10/ipynb/snippet_10_11.ipynb)

![Intake form with insurance details](img/snippet_10_11.png)

Add the emergency contacts table. Open the PDF in a form-capable viewer to try the fields.

```python
# snippet_10_12.ipynb
from borb.pdf import (
    CheckBox,
    Document,
    DropDownList,
    FixedColumnWidthTable,
    HorizontalBreak,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
    Standard14Fonts,
    Table,
    TextBox,
    X11Color,
)

doc: Document = Document()

page: Page = Page()
doc.append_page(page)

layout: PageLayout = SingleColumnLayout(page)

# add a title
layout.append_layout_element(
    Paragraph(
        "PATIENT INTAKE FORM",
        font=Standard14Fonts.get("Courier-Bold"),
        padding_bottom=4,
        padding_left=2,
        padding_right=2,
        padding_top=1,
        font_size=18,
        font_color=X11Color.WHITE,
        background_color=X11Color.RED,
    )
)

# add some initial questions
layout.append_layout_element(
    FixedColumnWidthTable(number_of_rows=5, number_of_columns=2)
    .append_layout_element(Paragraph("First Name:"))
    .append_layout_element(TextBox())
    .append_layout_element(Paragraph("Last Name:"))
    .append_layout_element(TextBox())
    .append_layout_element(Paragraph("Age:"))
    .append_layout_element(DropDownList([f"{i}" for i in range(18, 100)]))
    .append_layout_element(Paragraph("Height:"))
    .append_layout_element(DropDownList([f"1m{i}" for i in range(50, 100)]))
    .append_layout_element(Paragraph("Weight:"))
    .append_layout_element(DropDownList([f"{i}kg" for i in range(50, 200)]))
    .set_padding_on_all_cells(padding_bottom=2, padding_left=2, padding_right=2, padding_top=2)
    .no_borders()
)

# add horizontal rule
layout.append_layout_element(HorizontalBreak())

# add insurance information
layout.append_layout_element(
    FixedColumnWidthTable(number_of_rows=2, number_of_columns=6)
    .append_layout_element(Paragraph("Insurance Co.:"))
    .append_layout_element(TextBox())
    .append_layout_element(Paragraph("Policy Nr.:"))
    .append_layout_element(TextBox())
    .append_layout_element(Paragraph("Group Nr.:"))
    .append_layout_element(TextBox())
    .append_layout_element(Table.TableCell(Paragraph("Subscribers Name:"), column_span=2))
    .append_layout_element(Table.TableCell(TextBox(), column_span=2))
    .append_layout_element(Paragraph("SSN:"))
    .append_layout_element(TextBox())
    .set_padding_on_all_cells(padding_bottom=2, padding_left=2, padding_right=2, padding_top=2)
    .no_borders()
)

# add horizontal rule
layout.append_layout_element(HorizontalBreak())

# add paragraph explaining 'emergency contact / release of information'
layout.append_layout_element(
    Paragraph(
        "Emergency Contact (EC) / Release of Information (ROI): please check the boxes that apply."
    )
)
layout.append_layout_element(
    Paragraph(
        "Name of the person we may contact in case of emergency / or we may release information to:"
    )
)

# add table
layout.append_layout_element(
    FixedColumnWidthTable(number_of_rows=4, number_of_columns=5, column_widths=[2, 2, 2, 1, 1])
    .append_layout_element(Paragraph("Name", font=Standard14Fonts.get("Helvetica-Bold")))
    .append_layout_element(Paragraph("Phone", font=Standard14Fonts.get("Helvetica-Bold")))
    .append_layout_element(Paragraph("Relationship", font=Standard14Fonts.get("Helvetica-Bold")))
    .append_layout_element(Paragraph("EC", font=Standard14Fonts.get("Helvetica-Bold")))
    .append_layout_element(Paragraph("ROI", font=Standard14Fonts.get("Helvetica-Bold")))
    .append_layout_element(TextBox())
    .append_layout_element(TextBox())
    .append_layout_element(TextBox())
    .append_layout_element(CheckBox())
    .append_layout_element(CheckBox())
    .append_layout_element(TextBox())
    .append_layout_element(TextBox())
    .append_layout_element(TextBox())
    .append_layout_element(CheckBox())
    .append_layout_element(CheckBox())
    .append_layout_element(TextBox())
    .append_layout_element(TextBox())
    .append_layout_element(TextBox())
    .append_layout_element(CheckBox())
    .append_layout_element(CheckBox())
    .set_padding_on_all_cells(padding_bottom=2, padding_left=2, padding_right=2, padding_top=2)
    .no_borders()
)

PDF.write(what=doc, where_to="output.pdf")

```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/10/ipynb/snippet_10_12.ipynb)

![Intake form with a table for emergency contacts](img/snippet_10_12.png)

## 10.2 Creating a train ticket

Give the ticket a custom page size, then use a two-column table for labels and values. The QR code encodes only the example's ticket ID and doesn't verify a booking. Install `borb[image]` for QR generation.

```python
# snippet_10_13.ipynb
from borb.pdf import (
    Document, FixedColumnWidthTable, HexColor, Page, Paragraph, PDF,
    QRCode, SingleColumnLayout, Standard14Fonts,
)

document = Document()
page = Page(width_in_points=420, height_in_points=300)
document.append_page(page)
layout = SingleColumnLayout(
    page, margin_bottom=18, margin_left=20, margin_right=20, margin_top=18
)
bold = Standard14Fonts.get("Helvetica-Bold")
blue = HexColor("#145B73")
ticket_id = "DEMO-TRAIN-014"

layout.append_layout_element(
    Paragraph("Coastal Rail | Sample ticket", font=bold, font_size=21, font_color=blue)
)
layout.append_layout_element(Paragraph("SAMPLE ONLY. Not valid for travel."))

details = FixedColumnWidthTable(number_of_rows=4, number_of_columns=2)
for label, value in [
    ("From", "Harbor Central"),
    ("To", "Dune Bay"),
    ("Departure", "14 June 2027, 09:20"),
    ("Seat", "Coach B, 12A"),
]:
    details.append_layout_element(Paragraph(label, font=bold))
    details.append_layout_element(Paragraph(value))
layout.append_layout_element(details.no_borders())
layout.append_layout_element(QRCode(qr_code_data=ticket_id, size=(54, 54)))
layout.append_layout_element(Paragraph(ticket_id, font_size=9))

PDF.write(what=document, where_to="sample-train-ticket.pdf")
```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/10/ipynb/snippet_10_13.ipynb)

![Fictional train ticket with route, departure, seat and QR code](img/snippet_10_13.png)

## 10.3 Creating a movie ticket

Reuse the small-page layout, but make the title, screening time and seat easy to find at a glance. This example uses only text, borders and colors, so it needs no image package.

```python
# snippet_10_14.ipynb
from borb.pdf import (
    Document, FixedColumnWidthTable, HexColor, Page, Paragraph, PDF,
    SingleColumnLayout, Standard14Fonts,
)

document = Document()
page = Page(width_in_points=420, height_in_points=200)
document.append_page(page)
layout = SingleColumnLayout(
    page, margin_bottom=18, margin_left=20, margin_right=20, margin_top=18
)
bold = Standard14Fonts.get("Helvetica-Bold")
layout.append_layout_element(
    Paragraph(
        "The Lighthouse | Sample ticket",
        font=bold,
        font_size=22,
        font_color=HexColor("#FFFFFF"),
        background_color=HexColor("#263A5C"),
        padding_bottom=8,
        padding_left=10,
        padding_top=8,
    )
)
layout.append_layout_element(Paragraph("Harbor Cinema · 14 June 2027 · 19:30"))

details = FixedColumnWidthTable(number_of_rows=2, number_of_columns=2)
details.append_layout_element(Paragraph("Screen", font=bold))
details.append_layout_element(Paragraph("Seat", font=bold))
details.append_layout_element(Paragraph("2", font_size=18))
details.append_layout_element(Paragraph("F12", font_size=18))
layout.append_layout_element(details.no_borders())

layout.append_layout_element(Paragraph("SAMPLE ONLY. Not valid for admission."))
PDF.write(what=document, where_to="sample-movie-ticket.pdf")
```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/10/ipynb/snippet_10_14.ipynb)

![Fictional movie ticket with a dark title banner and the screen and seat](img/snippet_10_14.png)
