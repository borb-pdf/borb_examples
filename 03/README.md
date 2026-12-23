# 3. Images

![](img/undraw_photograph.png)

Use `Image` to place a photo or illustration, and specialized elements when you need the image generated for you. Install the [image extra](../README.md#get-started) before running these examples. Layout sizes are in PDF points, not source-image pixels.

## 3.1 Load an image

### 3.1.1 Load an image from a URL

Pass a public image URL to `Image`. This example needs network access and the `image` extra; use a local file instead if the URL isn't reachable.

```python
# snippet_03_01.ipynb
from borb.pdf import Document, Image, Page, PageLayout, PDF, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add an Image
l.append_layout_element(
    Image(
        bytes_path_pil_image_or_url="https://images.unsplash.com/photo-1717942110740-80424da8eccc?w=640",
        size=(100, 100),
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")
```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/03/ipynb/snippet_03_01.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Photo fetched from a URL and placed on a PDF page](img/snippet_03_01.png)

### 3.1.2 Load an image from a local file

Pass a `pathlib.Path` when you have an image on disk. This example uses `requests` to download a photograph before adding it to the PDF. Install `requests` for the download step.

```python
# snippet_03_02.ipynb
from borb.pdf import Document, Image, Page, PageLayout, PDF, SingleColumnLayout
import pathlib
import requests

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Download the Image
response = requests.get(
    "https://images.unsplash.com/photo-1525275963076-7a70249a9925",
    timeout=30,
)
response.raise_for_status()
pathlib.Path("image.jpg").write_bytes(response.content)

# Add an Image
l.append_layout_element(
    Image(
        bytes_path_pil_image_or_url=pathlib.Path("image.jpg"),
        size=(100, 100),
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")
```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/03/ipynb/snippet_03_02.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![A photograph loaded into the PDF from a local JPEG](img/snippet_03_02.png)

### 3.1.3 Style an image

Apply the same layout properties to an image as you would to text. This example centers a downloaded photograph and gives it a black border.

```python
# snippet_03_03.ipynb
from borb.pdf import (
    Document,
    Image,
    LayoutElement,
    Page,
    PageLayout,
    PDF,
    SingleColumnLayout,
    X11Color,
)
import pathlib
import requests

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Download the Image
response = requests.get(
    "https://images.unsplash.com/photo-1525275963076-7a70249a9925",
    timeout=30,
)
response.raise_for_status()
pathlib.Path("image.jpg").write_bytes(response.content)

# Add an Image with properties
l.append_layout_element(
    Image(
        bytes_path_pil_image_or_url=pathlib.Path("image.jpg"),
        size=(150, 150),
        border_width_top=2,
        border_width_right=2,
        border_width_bottom=2,
        border_width_left=2,
        border_color=X11Color.BLACK,
        horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE,
        vertical_alignment=LayoutElement.VerticalAlignment.MIDDLE,
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")
```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/03/ipynb/snippet_03_03.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![A centered photograph with a black border](img/snippet_03_03.png)

## 3.2 Find a photo with `Unsplash`

This example calls the [Unsplash API](https://unsplash.com/developers). Set `UNSPLASH_API_KEY` in your environment before running it; don't paste a key into a shared notebook. The result depends on the photos returned by the service.

```python
# snippet_03_04.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, SingleColumnLayout, Unsplash

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add an Image from Unsplash
l.append_layout_element(
    Unsplash(
        keywords=["cherry", "blossom"],
        size=(100, 100),
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")
```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/03/ipynb/snippet_03_04.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Cherry blossom photo returned by the Unsplash search](img/snippet_03_04.png)

## 3.3 Generate an image with `OpenAIImage`

Use `OpenAIImage` to generate an illustration from a text prompt and place it in a PDF. This element uses OpenAI's GPT Image API. It requires internet access and an [OpenAI API key](https://platform.openai.com/api-keys). Image generation incurs API charges.

Install the current borb source with the `image` and `genai` extras; the released 3.0.9 wheel does not yet include `OpenAIImage`:

```bash
python -m pip install "borb[image,genai] @ git+https://github.com/borb-pdf/borb.git@8374a474315264dd5d0861275467597c076aaf5d"
```

The example reads `OPENAI_API_KEY` from your environment, or prompts for it without echoing the key. It places the generated image in a 100 × 100 point box on the page.

```python
# snippet_03_05.ipynb
import os
from getpass import getpass

from borb.pdf import Document, OpenAIImage, Page, PageLayout, PDF, SingleColumnLayout

# Set the API key without displaying it.
if not os.environ.get("OPENAI_API_KEY"):
    os.environ["OPENAI_API_KEY"] = getpass("OpenAI API key: ")

# Create an empty document and page.
d: Document = Document()
p: Page = Page()
d.append_page(p)

# Add an image generated from a text prompt.
l: PageLayout = SingleColumnLayout(p)
l.append_layout_element(
    OpenAIImage(
        prompt="A rotund yellow bird enjoying life",
        size=(100, 100),
    )
)

# Write the PDF.
PDF.write(what=d, where_to="output.pdf")
```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/03/ipynb/snippet_03_05.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Example of a generated yellow bird embedded on a PDF page](img/snippet_03_05.png)

This preview is from an earlier image-generation run with the same prompt. The generated illustration will vary.

## 3.4 Add a barcode

Use `Barcode` with the format your reader expects. Install the `image` extra for the barcode dependency; scan the finished PDF if the code will be used in production.

```python
# snippet_03_06.ipynb
from borb.pdf import Barcode, Document, Page, PageLayout, PDF, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Barcode
l.append_layout_element(
    Barcode(
        barcode_data="0123456789",
        barcode_type=Barcode.BarcodeType.CODE_39,
        size=(100, 100),
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")
```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/03/ipynb/snippet_03_06.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Example barcode rendered on a PDF page](img/snippet_03_06.png)

## 3.5 Add a QR code

### 3.5.1 Regular QR codes

Use `QRCode` for text or URLs that a scanner can read. The `image` extra includes Segno, which generates the code.

```python
# snippet_03_07.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, QRCode, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a QR code
l.append_layout_element(
    QRCode(
        qr_code_data="borbpdf.com",
        qr_code_type=QRCode.QRCodeType.REGULAR,
        size=(100, 100),
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")
```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/03/ipynb/snippet_03_07.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Regular QR code](img/snippet_03_07.png)

### 3.5.2 Micro QR codes

Use the Micro QR variant for short values when space is limited. Not every scanner supports it.

```python
# snippet_03_08.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, QRCode, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a QR code
l.append_layout_element(
    QRCode(
        qr_code_data="borbpdf.com",
        qr_code_type=QRCode.QRCodeType.MICRO,
        size=(100, 100),
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")
```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/03/ipynb/snippet_03_08.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Micro QR code](img/snippet_03_08.png)

## 3.6 Add an avatar

`Avatar` builds an illustration from the selected options. It uses the avatar dependency in the `image` extra.

```python
# snippet_03_09.ipynb
from borb.pdf import Avatar, Document, Page, PageLayout, PDF, SingleColumnLayout, X11Color

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add an avatar
l.append_layout_element(
    Avatar(
        background_circle_color=X11Color.BLUE,
        clothing_type=Avatar.ClothingType.BLAZER_AND_SHIRT,
        eye_type=Avatar.EyeType.HAPPY,
        facial_hair_type=Avatar.FacialHairType.BEARD_LIGHT,
        hair_color_type=Avatar.HairColorType.BLACK,
        mouth_type=Avatar.MouthType.SERIOUS,
        top_of_head_type=Avatar.TopOfHeadType.SHORT_HAIR_THE_CAESAR,
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")
```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/03/ipynb/snippet_03_09.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Generated avatar](img/snippet_03_09.png)

## 3.7 Add a chart

Build the plot in Matplotlib and pass it to `Chart`. This example plots a sine wave sampled in degrees.

```python
# snippet_03_10.ipynb
from borb.pdf import Chart, Document, Page, PageLayout, PDF, SingleColumnLayout
import math
import matplotlib.pyplot as plt

def create_plot():

    # Data for the plot
    x = [i for i in range(0, 360, 5)]
    y = [math.sin(math.radians(x)) * 10 for x in x]

    # Create the plot
    plt.plot(x, y, marker="o", linestyle="-", color="b", label="10 sin(x)")

    # Add labels and title
    plt.xlabel("Angle (degrees)")
    plt.ylabel("Value")
    plt.title("Simple Plot of y = sin(x) * 10")

    # return
    return plt


# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add an Image
l.append_layout_element(
    Chart(
        matplotlib_plt=create_plot(),
        size=(100, 100),
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")
```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/03/ipynb/snippet_03_10.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Sine wave chart with the horizontal axis labeled in degrees](img/snippet_03_10.png)

## 3.8 Add an emoji

Use a predefined `Emoji` element when you want a pictogram rendered as an image. This example adds an aerial tramway.

```python
# snippet_03_11.ipynb
from borb.pdf import Document, Emoji, Page, PageLayout, PDF, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add an Image
l.append_layout_element(Emoji.AERIAL_TRAMWAY)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")
```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/03/ipynb/snippet_03_11.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Aerial tramway emoji](img/snippet_03_11.png)

## 3.9 Add a screenshot

`Screenshot` captures the current desktop when the script runs and embeds it in the PDF. Run it on a desktop with screen capture available; in a headless environment, such as a typical Colab runtime, borb logs a warning and substitutes a blank image. Check what is visible on the desktop before capturing it.

```python
# snippet_03_12.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, Screenshot, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add an Image
l.append_layout_element(Screenshot(size=(240, 135)))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")
```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/03/ipynb/snippet_03_12.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Example desktop screenshot placed on a PDF page](img/snippet_03_12.png)

## 3.10 Add an equation

`Equation` renders mathematical notation using Matplotlib. Use a raw string for backslashes in the equation and set `font_size` in points.

```python
# snippet_03_13.ipynb
from borb.pdf import Document, Equation, Page, PageLayout, PDF, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add an Image
l.append_layout_element(
    Equation(
        latex_syntax=r"x = \frac {-b \pm \sqrt{b^2 -4ac}} {2a}",
        font_size=12,
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")
```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/03/ipynb/snippet_03_13.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Mathematical equation rendered in a PDF](img/snippet_03_13.png)

Use an existing file or image bytes when you need reproducible output. Use `OpenAIImage` to generate an illustration from a prompt, or a specialized element for barcodes, charts and equations. [Try the exercises](EXERCISES_03.md).
