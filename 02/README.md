# 2. Using text in `borb` 📝

![](img/undraw_font.png)

## 2.0 The `Paragraph` hierarchy

`Paragraph` is the usual choice for a block with one style. Use `HeterogeneousParagraph` for mixed inline styles, `MarkdownParagraph` for supported Markdown syntax, or `Heading` for a title or section heading. The diagram shows how these classes relate.

```mermaid
---
config:
  theme: default
---
graph TD
    LayoutElement
    HeterogeneousParagraph --> LayoutElement
    HomogeneousParagraph --> HeterogeneousParagraph
    Paragraph --> HomogeneousParagraph
    Heading --> Paragraph
    MarkdownParagraph --> HeterogeneousParagraph

    %% Define classes
    classDef gray fill:#ccc,stroke:#999,stroke-width:1px;
    classDef highlight fill:#F1CD2E,stroke:#999,stroke-width:2px;

    %% Assign classes
    class LayoutElement highlight;
    class HeterogeneousParagraph,HomogeneousParagraph,Paragraph,Heading,MarkdownParagraph gray;
```

## 2.1 Fonts

`Paragraph` defaults to Helvetica. Choose a standard PDF font, load a TrueType file, or fetch a font with the optional Google Fonts API.

### 2.1.1 Using another standard 14 font

```python
# snippet_02_01.ipynb
from borb.pdf import (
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

# Add a Paragraph
l.append_layout_element(Paragraph("Hello World!", font="Courier"))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_01.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Courier text](img/snippet_02_01.png)

Pass `font="Courier"` to use one of the standard 14 PDF fonts. No download is needed. Other accepted names include `Helvetica`, `Helvetica-Bold`, and `Times-Roman`.

---

### 2.1.2 Loading a `Font` from a `.ttf` file

```python
# snippet_02_02.ipynb
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

from borb.pdf import Document, Page, Paragraph, PDF, SingleColumnLayout, TrueTypeFont

font_url = (
    "https://raw.githubusercontent.com/google/fonts/"
    "ba5b6e57f9ba58c967fbe54dafb5eaa12fcc77c9/ofl/lobster/Lobster-Regular.ttf"
)
with TemporaryDirectory() as directory:
    font_file = Path(directory) / "Lobster-Regular.ttf"
    with urlopen(font_url, timeout=30) as response:
        font_file.write_bytes(response.read())

    document = Document()
    page = Page()
    document.append_page(page)
    font = TrueTypeFont.from_file(font_file)
    SingleColumnLayout(page).append_layout_element(Paragraph("Hello World!", font=font))
    PDF.write(what=document, where_to="output.pdf")
```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_02.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Text set in the Lobster font](img/snippet_02_02.png)

Install the [text extra](../README.md#get-started). The script downloads the open-source Lobster font into a temporary directory, loads it with `TrueTypeFont.from_file()`, and embeds it in the PDF. If you have your own font file, pass its local path instead. Check that the font license permits embedding.

---

### 2.1.3 Using the Google Fonts API

```python
# snippet_02_03.ipynb
import os

from borb.pdf import Document, GoogleTrueTypeFont, Page, Paragraph, PDF, SingleColumnLayout

if not os.environ.get("GOOGLE_FONTS_API_KEY"):
    print("Set GOOGLE_FONTS_API_KEY to run this optional example.")
else:
    font = GoogleTrueTypeFont.from_google_font_api(name="Acme")
    if font is None:
        raise RuntimeError("Google Fonts did not return Acme.")

    document = Document()
    page = Page()
    document.append_page(page)
    SingleColumnLayout(page).append_layout_element(Paragraph("Hello World!", font=font))
    PDF.write(what=document, where_to="output.pdf")
```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_03.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Text set in the Acme font](img/snippet_02_03.png)

This example is optional. Install the [text extra](../README.md#get-started) and set `GOOGLE_FONTS_API_KEY` in your environment. Do not put your [API key](https://developers.google.com/fonts/docs/developer_api#identifying_your_application_to_google) in the script or notebook. The example skips the API call when the variable is missing.

---
<div style="page-break-before: always;"></div>

## 2.2 Setting the `font_color`

Set `font_color` on a paragraph. Choose a palette for a named preset or a color model when you know the component values. The examples repeat the same text so you can compare the colors.

### 2.2.1 Using `X11Color`

```python
# snippet_02_04.ipynb
from borb.pdf import (
    Document,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
    X11Color,
)

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Paragraph
l.append_layout_element(Paragraph("Hello World!", font_color=X11Color.YELLOW_MUNSELL))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_04.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Yellow text using an X11 preset](img/snippet_02_04.png)

Choose a named preset such as `X11Color.YELLOW_MUNSELL`, `X11Color.RED`, or `X11Color.HONEYDEW`.

---

### 2.2.2 Using `PantoneColor`

```python
# snippet_02_05.ipynb
from borb.pdf import (
    Document,
    Page,
    PageLayout,
    PantoneColor,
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

# Add a Paragraph
l.append_layout_element(
    Paragraph("Hello World!", font_color=PantoneColor.CANARY_YELLOW)
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_05.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Text in Canary Yellow](img/snippet_02_05.png)

`PantoneColor.CANARY_YELLOW` selects a named preset. This example uses its RGB value; it does not create a Pantone spot-color separation.

---

### 2.2.3 Using `FarrowAndBallColor`

```python
# snippet_02_06.ipynb
from borb.pdf import (
    Document,
    FarrowAndBallColor,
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

# Add a Paragraph
l.append_layout_element(
    Paragraph("Hello World!", font_color=FarrowAndBallColor.DAYROOM_YELLOW)
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_06.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Text in Dayroom Yellow](img/snippet_02_06.png)

`FarrowAndBallColor.DAYROOM_YELLOW` selects a named preset. Other presets include `HAGUE_BLUE` and `CALKE_GREEN`.

---

### 2.2.4 Using `HexColor`

```python
# snippet_02_07.ipynb
from borb.pdf import (
    Document,
    HexColor,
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

# Add a Paragraph
l.append_layout_element(Paragraph("Hello World!", font_color=HexColor("#F1CD2E")))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_07.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Text styled with a hex color](img/snippet_02_07.png)

Use `HexColor("#F1CD2E")` when you have a six-digit RGB hex value, such as a color from a design system.

---

### 2.2.5 Using `RGBColor`


```python
# snippet_02_08.ipynb
from borb.pdf import (
    Document,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    RGBColor,
    SingleColumnLayout,
)

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Paragraph
l.append_layout_element(
    Paragraph("Hello World!", font_color=RGBColor(red=241, green=205, blue=46))
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_08.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Text styled with RGB components](img/snippet_02_08.png)

Pass integers from 0 to 255 to `RGBColor` when you know the individual red, green, and blue channels.

---

### 2.2.6 Using `CMYKColor`

```python
# snippet_02_09.ipynb
from borb.pdf import (
    CMYKColor,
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

# Add a Paragraph
l.append_layout_element(
    Paragraph(
        "Hello World!",
        font_color=CMYKColor(cyan=0, magenta=0.15, yellow=0.81, key=0.05),
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_09.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Text styled with CMYK components](img/snippet_02_09.png)

Pass cyan, magenta, yellow, and black to `CMYKColor` as fractions from 0 to 1. Printed color depends on the print workflow and color management.

---

### 2.2.7 Using `HSVColor`

```python
# snippet_02_10.ipynb
from borb.pdf import (
    Document,
    HSVColor,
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

# Add a Paragraph
l.append_layout_element(
    Paragraph(
        "Hello World!", font_color=HSVColor(hue=49, saturation=0.81, value=0.95)
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_10.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Text styled with HSV components](img/snippet_02_10.png)

Pass hue in degrees from 0 to 360, and saturation and value as fractions from 0 to 1. For example, `HSVColor(hue=120, saturation=1, value=1)` represents green.

---

### 2.2.8 Using `ColorScheme`

```python
# snippet_02_11.ipynb
from borb.pdf import (
    Color,
    ColorScheme,
    Document,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
    X11Color,
)

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Paragraph
c0: Color = X11Color.YELLOW_MUNSELL
c1: Color = ColorScheme.complementary_color(c0)
l.append_layout_element(Paragraph("Hello World!", font_color=c0))
l.append_layout_element(Paragraph("Hello World!", font_color=c1))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_11.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Text in complementary colors](img/snippet_02_11.png)

`ColorScheme.complementary_color()` returns the color on the opposite side of the hue wheel.

<div style="page-break-before: always;"></div>

---

## 2.3 Setting `word_spacing` and `character_spacing`

**Word spacing** controls the amount of space between words. Adjusting it can enhance readability or fit text into specific layouts. To modify word spacing in borb, use the `word_spacing` parameter in the `Paragraph` class as shown in the example above.

```python
# snippet_02_12.ipynb
from borb.pdf import Document, Page, PageLayout, Paragraph, PDF, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Paragraph
l.append_layout_element(Paragraph("Hello World!", word_spacing=0.5))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_12.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Increased word spacing](img/snippet_02_12.png)

**Character spacing** affects the space between individual characters. It can be used to improve legibility or achieve design effects. In borb, set character spacing by using the `character_spacing` parameter in the `Paragraph` class.

```python
# snippet_02_13.ipynb
from borb.pdf import Document, Page, PageLayout, Paragraph, PDF, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Paragraph
l.append_layout_element(Paragraph("Hello World!", character_spacing=0.5))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_13.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Increased character spacing](img/snippet_02_13.png)

---

## 2.4 Using `Alignment` on `Paragraph` objects

`Alignment` is the process of determining where (in the available space) a `LayoutElement` should be positioned. For any `LayoutElement`, there are at least 2 kinds of alignment: `horizontal_alignment` & `vertical_alignment`. For `LayoutElement` implementations that contain text, you can also set the `text_alignment` parameter to control the alignment of the text within the element.

### 2.4.1 Horizontal Alignment

`horizontal_alignment` specifies the positioning of the `LayoutElement` within the available space. Options include `LEFT`, `CENTERED`, or `RIGHT`.

```python
# snippet_02_14.ipynb
from borb.pdf import (
    Document,
    LayoutElement,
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

# Add a Paragraph
l.append_layout_element(
    Paragraph(
        "Hello World!", horizontal_alignment=LayoutElement.HorizontalAlignment.RIGHT
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_14.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![A right-positioned paragraph](img/snippet_02_14.png)

### 2.4.2 Vertical Alignment

`vertical_alignment` specifies the positioning of the `LayoutElement` within the available space. Options include `TOP`, `MIDDLE`, or `BOTTOM`.

```python
# snippet_02_15.ipynb
from borb.pdf import (
    Document,
    LayoutElement,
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

# Add a Paragraph
l.append_layout_element(
    Paragraph("Hello World!", vertical_alignment=LayoutElement.VerticalAlignment.MIDDLE)
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_15.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![A vertically centered paragraph](img/snippet_02_15.png)

### 2.4.3 Text Alignment

`text_alignment` specifies the alignment of text within a `LayoutElement`. Options include `LEFT`, `CENTERED`, `RIGHT`, or `JUSTIFIED`, determining how the text is positioned horizontally within the element.

```python
# snippet_02_16.ipynb
from borb.pdf import (
    Document,
    LayoutElement,
    Lipsum,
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

# Add a Paragraph
# In order to really demonstrate the effect of text_alignment, we need enough text
# here we are using Lipsum to generate some demo text for us.
l.append_layout_element(
    Paragraph(
        Lipsum.generate_lorem_ipsum(512),
        text_alignment=LayoutElement.TextAlignment.RIGHT,
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_16.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Right-aligned lines in a paragraph](img/snippet_02_16.png)

## 2.5 Setting the border(s)

This section demonstrates how to set borders for a `Paragraph` in a PDF document using the `borb` library. The example below shows how to create a document with a single page and add a paragraph with customized borders.

```python
# snippet_02_17.ipynb
from borb.pdf import (
    Document,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
    X11Color,
)

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Paragraph
l.append_layout_element(
    Paragraph(
        "Hello World!",
        border_width_top=1,
        border_width_right=1,
        border_width_bottom=1,
        border_width_left=1,
        border_color=X11Color.YELLOW_MUNSELL,
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_17.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![A yellow border around a paragraph](img/snippet_02_17.png)

Set `border_width_*` independently for each side. The example uses a one-point border on all sides. For a dashed border, try `border_dash_pattern=[3, 2]`.

---

## 2.6 Setting the `background_color`

Specify the `background_color` parameter within the `Paragraph` constructor to set the background color. In this case, `X11Color.YELLOW_MUNSELL` is used to give the paragraph a yellow background.

```python
# snippet_02_18.ipynb
from borb.pdf import (
    Document,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
    X11Color,
)

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Paragraph
l.append_layout_element(
    Paragraph(
        "Hello World!",
        font_color=X11Color.WHITE,
        background_color=X11Color.YELLOW_MUNSELL,
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_18.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Text with a yellow background](img/snippet_02_18.png)

## 2.7 Setting the `font_size`

Use the `Paragraph` class to create text elements. You can specify the `font_size` parameter to adjust the size of the text:
- The first paragraph, `"Hello Smaller World!"`, is created with a `font_size` of `8`, making the text smaller.
- The second paragraph, `"Hello World!"`, uses the default font size (12).
- The third paragraph, `"Hello Larger World!"`, is created with a `font_size` of `16`, making the text larger.

```python
# snippet_02_19.ipynb
from borb.pdf import Document, Page, PageLayout, Paragraph, PDF, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Paragraph
l.append_layout_element(Paragraph("Hello Smaller World!", font_size=8))
l.append_layout_element(Paragraph("Hello World!"))
l.append_layout_element(Paragraph("Hello Larger World!", font_size=16))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_19.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Text set in different sizes](img/snippet_02_19.png)

<div style="page-break-before: always;"></div>

## 2.8 Combining it all

In this section, we bring together various features demonstrated in previous examples to create a comprehensive PDF document using borb. This example illustrates how to combine different text styling options, such as font size, font type, and color.

```python
# snippet_02_20.ipynb
from borb.pdf import (
    Document,
    Lipsum,
    Page,
    PageLayout,
    Paragraph,
    PDF,
    SingleColumnLayout,
    Standard14Fonts,
    X11Color,
)

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a title Paragraph
l.append_layout_element(
    Paragraph(
        "Hello Larger World!",
        font="Helvetica-Bold",
        font_size=18,
        font_color=X11Color.YELLOW_MUNSELL,
    )
)

# Add 5 Paragraphs of randomly generated text
for _ in range(0, 5):
    l.append_layout_element(Paragraph(Lipsum.generate_lorem_ipsum(512)))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/02/ipynb/snippet_02_20.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![A styled title followed by body paragraphs](img/snippet_02_20.png)

## Summary

- **Fonts**:
  - **`Standard14Fonts.get(font_name)`**: Retrieves a font from the standard 14 fonts.
  - **`TrueTypeFont.from_file(file_path)`**: Loads a font from a .ttf file.
  - **`GoogleTrueTypeFont.from_google_font_api(name)`**: Fetches a font using the Google Fonts API.
  - **`font_size`**: Adjusts the size of the text.
- **Colors**:
  - **Color Classes**: Use **`X11Color`**, **`RGBColor`**, **`PantoneColor`**, **`FarrowAndBallColor`**, **`HexColor`**, **`CMYKColor`** or **`HSVColor`** to define colors.
  - Use **`ColorScheme`** to generate colors that go well together.
  - **`font_color`**: Defines the text color using various color classes.
  - **`background_color`**: Sets the background color of the paragraph.
- **Spacing**
  - **`word_spacing`**: Controls the spacing between words.
  - **`character_spacing`**: Controls the spacing between characters.
- **Alignment**:
  - **`horizontal_alignment`**: Positions text horizontally (e.g., `LEFT`, `CENTERED`, `RIGHT`).
  - **`vertical_alignment`**: Positions text vertically (e.g., `TOP`, `MIDDLE`, `BOTTOM`).
  - **`text_alignment`**: Aligns text within its element (e.g., `LEFT`, `CENTERED`, `RIGHT`, `JUSTIFIED`).
- **Borders**
  - **`border_width_*`**: Defines the width of the border on specified sides (`top`, `right`, `bottom`, `left`).
  - **`border_color`**: Sets the border color.
  - **`border_dash_pattern`**: Specifies the dash pattern for borders.
  - **`border_dash_phase`**: Sets the starting phase of the dash pattern.
