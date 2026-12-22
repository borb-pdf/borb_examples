# 7. Using `SmartArt`

![](img/undraw_mind_map.png)

Use `SmartArt` to build a flow diagram or a structured list from text and images. Each builder returns a layout element you can add to `SingleColumnLayout` just like a paragraph or table.

## 7.1 Displaying a process

Use a process diagram when the steps have a specific order. Choose a left-to-right, top-to-bottom, or wrapping layout based on the space you have.

### 7.1.1 Displaying a process using `bending_process`

Use `bending_process()` when a long sequence needs more than one row. Follow the arrows through the turn to read the steps in order.

```python
# snippet_07_01.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, SingleColumnLayout, SmartArt

# create a new Document
d: Document = Document()

# create a new Page
p: Page = Page()
d.append_page(p)

# use a PageLayout
l: PageLayout = SingleColumnLayout(p)

# create and add a piece of SmartArt
l.append_layout_element(
    SmartArt.bending_process(
        level_1_items=[
            "Vitamin C",
            "Potassium",
            "Vitamin A",
            "Healthy Fats",
            "Fiber",
            "Manganese",
            "Vitamin D",
        ],
    )
)

# store the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/07/ipynb/snippet_07_01.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Connected steps that wrap onto another row](img/snippet_07_01.png)

Set `background_color`, `level_1_font_color`, and `level_1_font_size` to match the diagram to the rest of the document.

```python
# snippet_07_02.ipynb
from borb.pdf import (
    Document,
    Page,
    PageLayout,
    PDF,
    SingleColumnLayout,
    SmartArt,
    X11Color,
)

# create a new Document
d: Document = Document()

# create a new Page
p: Page = Page()
d.append_page(p)

# use a PageLayout
l: PageLayout = SingleColumnLayout(p)

# create and add a piece of SmartArt
l.append_layout_element(
    SmartArt.bending_process(
        level_1_items=[
            "Vitamin C",
            "Potassium",
            "Vitamin A",
            "Healthy Fats",
            "Fiber",
            "Manganese",
            "Vitamin D",
        ],
        background_color=X11Color.YELLOW_MUNSELL,
        level_1_font_color=X11Color.BLACK,
    )
)

# store the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/07/ipynb/snippet_07_02.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![A bending process with customized colors](img/snippet_07_02.png)

### 7.1.2 Displaying a process using `horizontal_process`

Use `horizontal_process()` for a short left-to-right sequence. Each arrow connects one step to the next.

```python
# snippet_07_03.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, SingleColumnLayout, SmartArt

# create a new Document
d: Document = Document()

# create a new Page
p: Page = Page()
d.append_page(p)

# use a PageLayout
l: PageLayout = SingleColumnLayout(p)

# create and add a piece of SmartArt
l.append_layout_element(
    SmartArt.horizontal_process(
        level_1_items=[
            "Vitamin C",
            "Potassium",
            "Vitamin A",
        ],
    )
)

# store the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/07/ipynb/snippet_07_03.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Process steps arranged left to right](img/snippet_07_03.png)

### 7.1.3 Displaying a process using `horizontal_pie_process`

Use `horizontal_pie_process()` when you want to show progress visually. Each circular marker fills a little more than the previous one.

```python
# snippet_07_04.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, SingleColumnLayout, SmartArt

# create a new Document
d: Document = Document()

# create a new Page
p: Page = Page()
d.append_page(p)

# use a PageLayout
l: PageLayout = SingleColumnLayout(p)

# create and add a piece of SmartArt
l.append_layout_element(
    SmartArt.horizontal_pie_process(
        level_1_items=["Cherries", "Papaya"],
        level_2_items=[
            ["Vitamin C", "Potassium"],
            ["Vitamin C", "Vitamin A"],
        ],
    )
)

# store the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/07/ipynb/snippet_07_04.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Process diagram with progressively filled circles](img/snippet_07_04.png)

### 7.1.4 Displaying a process using `vertical_process`

Use `vertical_process()` when you have more height than width. The arrows run from top to bottom.

```python
# snippet_07_05.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, SingleColumnLayout, SmartArt

# create a new Document
d: Document = Document()

# create a new Page
p: Page = Page()
d.append_page(p)

# use a PageLayout
l: PageLayout = SingleColumnLayout(p)

# create and add a piece of SmartArt
l.append_layout_element(
    SmartArt.vertical_process(
        level_1_items=[
            "Vitamin C",
            "Potassium",
            "Vitamin A",
            "Healthy Fats",
            "Fiber",
            "Manganese",
            "Vitamin D",
        ],
    )
)

# store the PDF
PDF.write(what=d, where_to="snippet_07_05.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/07/ipynb/snippet_07_05.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Process steps arranged vertically](img/snippet_07_05.png)

## 7.2 Displaying a list

Use a list diagram when you want to group, compare, or rank items instead of connecting them with arrows.

### 7.2.1 Displaying a list using `block_list`

Use `block_list()` to place related items in separate blocks without implying a sequence or rank.

```python
# snippet_07_06.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, SingleColumnLayout, SmartArt

# create a new Document
d: Document = Document()

# create a new Page
p: Page = Page()
d.append_page(p)

# use a PageLayout
l: PageLayout = SingleColumnLayout(p)

# create and add a piece of SmartArt
l.append_layout_element(
    SmartArt.block_list(
        level_1_items=[
            "Vitamin C",
            "Potassium",
            "Vitamin A",
            "Healthy Fats",
            "Fiber",
            "Manganese",
            "Vitamin D",
        ],
    )
)

# store the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/07/ipynb/snippet_07_06.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Labels in rectangular blocks](img/snippet_07_06.png)

### 7.2.2 Displaying a list using `horizontal_ascending_list`

Use `horizontal_ascending_list()` for a row of items that rise in steps. The height reflects the order of the input, not a measured value.

```python
# snippet_07_07.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, SingleColumnLayout, SmartArt

# create a new Document
d: Document = Document()

# create a new Page
p: Page = Page()
d.append_page(p)

# use a PageLayout
l: PageLayout = SingleColumnLayout(p)

# create and add a piece of SmartArt
l.append_layout_element(
    SmartArt.horizontal_ascending_list(
        level_1_items=[
            "Vitamin C",
            "Potassium",
            "Vitamin A",
            "Healthy Fats",
            "Fiber",
            "Manganese",
            "Vitamin D",
        ],
    )
)

# store the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/07/ipynb/snippet_07_07.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Labels arranged in ascending steps](img/snippet_07_07.png)

### 7.2.3 Displaying a list using `horizontal_bullet_list`

Use `horizontal_bullet_list()` to compare groups side by side. Give each heading in `level_1_items` a corresponding list of details in `level_2_items`.

```python
# snippet_07_08.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, SingleColumnLayout, SmartArt

# create a new Document
d: Document = Document()

# create a new Page
p: Page = Page()
d.append_page(p)

# use a PageLayout
l: PageLayout = SingleColumnLayout(p)

# create and add a piece of SmartArt
l.append_layout_element(
    SmartArt.horizontal_bullet_list(
        level_1_items=["Cherries", "Papaya"],
        level_2_items=[
            ["Vitamin C", "Potassium"],
            ["Vitamin C", "Vitamin A"],
        ],
    )
)

# store the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/07/ipynb/snippet_07_08.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Fruit categories with side-by-side bullet lists](img/snippet_07_08.png)

### 7.2.4 Displaying a list using `horizontal_descending_list`

Use `horizontal_descending_list()` to step down from left to right. Unlike a pyramid, each label occupies its own horizontal position.

```python
# snippet_07_09.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, SingleColumnLayout, SmartArt

# create a new Document
d: Document = Document()

# create a new Page
p: Page = Page()
d.append_page(p)

# use a PageLayout
l: PageLayout = SingleColumnLayout(p)

# create and add a piece of SmartArt
l.append_layout_element(
    SmartArt.horizontal_descending_list(
        level_1_items=[
            "Vitamin C",
            "Potassium",
            "Vitamin A",
            "Healthy Fats",
            "Fiber",
            "Manganese",
            "Vitamin D",
        ],
    )
)

# store the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/07/ipynb/snippet_07_09.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Labels arranged in descending steps](img/snippet_07_09.png)

### 7.2.5 Displaying a list using `horizontal_picture_list`

Use `horizontal_picture_list()` to pair each group with an image. The pictures, headings, and lists of details must be in the same order. This example uses Pillow to create two color tiles locally. Install it with `python -m pip install Pillow`.

```python
# snippet_07_10.ipynb
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image
from borb.pdf import Document, Page, PageLayout, PDF, SingleColumnLayout, SmartArt

# create a new Document
d: Document = Document()

# create a new Page
p: Page = Page()
d.append_page(p)

# use a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Generate picture tiles without downloading files.
with TemporaryDirectory() as folder:
    pictures = []
    for i, color in enumerate(("#AA1747", "#F5AB42")):
        picture = Path(folder) / f"tile-{i}.png"
        Image.new("RGB", (64, 64), color).save(picture)
        pictures.append(picture)

    # create and add a piece of SmartArt
    l.append_layout_element(
        SmartArt.horizontal_picture_list(
            pictures=pictures,
            level_1_items=["Cherries", "Papaya"],
            level_2_items=[
                ["Vitamin C", "Potassium"],
                ["Vitamin C", "Vitamin A"],
            ],
            picture_size=(64, 64),
        )
    )

    # store the PDF
    PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/07/ipynb/snippet_07_10.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Two fruit categories with images and details](img/snippet_07_10.png)

### 7.2.6 Displaying a list using `inverted_pyramid`

Use `inverted_pyramid()` for a stack that is widest at the top. Each entry becomes one band.

```python
# snippet_07_11.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, SingleColumnLayout, SmartArt

# create a new Document
d: Document = Document()

# create a new Page
p: Page = Page()
d.append_page(p)

# use a PageLayout
l: PageLayout = SingleColumnLayout(p)

# create and add a piece of SmartArt
l.append_layout_element(
    SmartArt.inverted_pyramid(
        level_1_items=[
            "Vitamin C",
            "Potassium",
            "Vitamin A",
            "Healthy Fats",
            "Fiber",
            "Manganese",
            "Vitamin D",
        ],
    )
)

# store the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/07/ipynb/snippet_07_11.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![An inverted pyramid made of text bands](img/snippet_07_11.png)

### 7.2.7 Displaying a list using `pyramid`

Use `pyramid()` for a stack that widens toward the base. Choose it when you want the relationships between layers to matter more than an item-by-item comparison.

```python
# snippet_07_12.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, SingleColumnLayout, SmartArt

# create a new Document
d: Document = Document()

# create a new Page
p: Page = Page()
d.append_page(p)

# use a PageLayout
l: PageLayout = SingleColumnLayout(p)

# create and add a piece of SmartArt
l.append_layout_element(
    SmartArt.pyramid(
        level_1_items=[
            "Vitamin C",
            "Potassium",
            "Vitamin A",
            "Healthy Fats",
            "Fiber",
            "Manganese",
            "Vitamin D",
        ],
    )
)

# store the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/07/ipynb/snippet_07_12.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![A pyramid made of text bands](img/snippet_07_12.png)

### 7.2.8 Displaying a list using `vertical_bullet_list`

Use `vertical_bullet_list()` when the groups need to stack on the page. Each heading is followed by its own bullet list.

```python
# snippet_07_13.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, SingleColumnLayout, SmartArt

# create a new Document
d: Document = Document()

# create a new Page
p: Page = Page()
d.append_page(p)

# use a PageLayout
l: PageLayout = SingleColumnLayout(p)

# create and add a piece of SmartArt
l.append_layout_element(
    SmartArt.vertical_bullet_list(
        level_1_items=["Cherries", "Papaya", "Avocado"],
        level_2_items=[
            ["Vitamin C", "Potassium"],
            ["Vitamin C", "Vitamin A"],
            ["Potassium", "Healthy Fats", "Fiber"],
        ],
    )
)

# store the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/07/ipynb/snippet_07_13.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Stacked fruit categories with bullet points](img/snippet_07_13.png)

### 7.2.9 Displaying a list using `vertical_picture_list`

Use `vertical_picture_list()` to stack groups with images and details. As with the horizontal version, the inputs are paired by index.

```python
# snippet_07_14.ipynb
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image
from borb.pdf import Document, Page, PageLayout, PDF, SingleColumnLayout, SmartArt

# create a new Document
d: Document = Document()

# create a new Page
p: Page = Page()
d.append_page(p)

# use a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Generate picture tiles without downloading files.
with TemporaryDirectory() as folder:
    pictures = []
    for i, color in enumerate(("#AA1747", "#F5AB42", "#7B9C41")):
        picture = Path(folder) / f"tile-{i}.png"
        Image.new("RGB", (64, 64), color).save(picture)
        pictures.append(picture)

    # create and add a piece of SmartArt
    l.append_layout_element(
        SmartArt.vertical_picture_list(
            pictures=pictures,
            level_1_items=["Cherries", "Papaya", "Avocado"],
            level_2_items=[
                ["Vitamin C", "Potassium"],
                ["Vitamin C", "Vitamin A"],
                ["Potassium", "Healthy Fats", "Fiber"],
            ],
            picture_size=(64, 64),
        )
    )

    # store the PDF
    PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/07/ipynb/snippet_07_14.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Three fruit categories with images and details](img/snippet_07_14.png)

## 7.3 Recap

- **Displaying a Process**:
    - `bending_process`: Create a flexible process diagram with customizable colors and fonts.
    - `horizontal_process`: Arrange process steps in a horizontal flow.
    - `horizontal_pie_process`: Display process steps using a pie chart-like structure.
    - `vertical_process`: Arrange process steps in a vertical sequence.

- **Displaying a List**:
    - `block_list`: Simple block-style list.
    - `horizontal_ascending_list`: Arrange items in a horizontally increasing sequence.
    - `horizontal_bullet_list`: Create a hierarchical bullet-pointed list.
    - `horizontal_descending_list`: Arrange items in a horizontally decreasing sequence.
    - `horizontal_picture_list`: Combine images with text in a horizontal layout.
    - `inverted_pyramid`: Display an inverted pyramid structure.
    - `pyramid`: Display a standard pyramid structure.
    - `vertical_bullet_list`: Create a multi-level vertical bullet list.
    - `vertical_picture_list`: Arrange images with text in a vertical format.

