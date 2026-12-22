# 4. Shapes, progress indicators, and maps

![](img/undraw_circles.png)

## 4.0 The `Shape` class hierarchy

`Shape` draws a path from points. `LineArt` supplies ready-made shapes; `Map` and the progress indicators cover more specific cases.

```mermaid
graph TD
    LayoutElement
    Shape --> LayoutElement
    ProgressBar --> LayoutElement
    ProgressSquare --> ProgressBar
    Map --> Shape
    MapOfOceania --> Map
    MapOfNorthAmerica --> Map
    MapOfTheContiguousUnitedStatesOfAmerica --> Map
    MapOfTheWorld --> Map
    MapOfAsia --> Map
    MapOfEurope --> Map
    MapOfAfrica --> Map
    MapOfSouthAmerica --> Map
    MapOfTheUnitedStatesOfAmerica --> Map

    %% Define classes
    classDef gray fill:#ccc,stroke:#999,stroke-width:1px;
    classDef highlight fill:#F1CD2E,stroke:#999,stroke-width:2px;

    %% Assign classes
    class LayoutElement highlight;
    class Shape,ProgressBar,ProgressSquare,Map,MapOfOceania,MapOfNorthAmerica,MapOfTheContiguousUnitedStatesOfAmerica,MapOfTheWorld,MapOfAsia,MapOfEurope,MapOfAfrica,MapOfSouthAmerica,MapOfTheUnitedStatesOfAmerica gray;
```

## 4.1 Specifying a `Shape` by hand

You can create custom shapes by manually specifying the `x` & `y` coordinates of each point that defines the shape. This flexibility allows you to design any shape you desire by plotting its vertices independently. The following example demonstrates how to specify a shape manually using the `Shape` class.

```python3
# snippet_04_01.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, Shape, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Shape
l.append_layout_element(
    Shape(
        coordinates=[
            (0.0, 0.0),
            (75.0, 0.0),
            (100.0, 100.0),
            (25.0, 100.0),
            (0.0, 0.0),
        ],
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/04/ipynb/snippet_04_01.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Four-sided shape drawn from coordinates](img/snippet_04_01.png)

The coordinates are connected in order. Repeat the first point at the end if you want to close the outline.

## 4.2 Using `LineArt`

Alternatively, you can use `LineArt` which already contains a lot of predefined `Shape`s. This feature allows you to quickly incorporate complex designs without manually specifying each point. The following example demonstrates how to use LineArt to add a shape to a PDF.

```python3
# snippet_04_02.ipynb
from borb.pdf import Document, LineArt, Page, PageLayout, PDF, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Shape
l.append_layout_element(LineArt.six_pointed_star())

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/04/ipynb/snippet_04_02.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Six-pointed star drawn using LineArt](img/snippet_04_02.png)

`LineArt.six_pointed_star()` returns a shape ready to append to the layout.

## 4.3 Setting `fill_color` and `stroke_color`

You can customize the appearance of shapes by setting their `fill_color` and `stroke_color`. These properties allow you to define the interior color and the outline color of a shape, respectively. The following example demonstrates how to apply these color settings to a shape.

```python3
# snippet_04_03.ipynb
from borb.pdf import (
    Document,
    Page,
    PageLayout,
    PDF,
    Shape,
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

# Add a Shape
l.append_layout_element(
    Shape(
        coordinates=[
            (0.0, 0.0),
            (75.0, 0.0),
            (100.0, 100.0),
            (25.0, 100.0),
            (0.0, 0.0),
        ],
        stroke_color=X11Color.YELLOW_MUNSELL,
        fill_color=X11Color.PRUSSIAN_BLUE,
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/04/ipynb/snippet_04_03.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Blue shape with a yellow outline](img/snippet_04_03.png)

`fill_color` colors the interior; `stroke_color` colors the outline. Here the dark-blue fill makes the yellow stroke easy to see.

## 4.4 Setting `line_width`

Adjusting the `line_width` of a shape allows you to control the thickness of its outline. This customization can enhance the appearance of shapes in your PDF documents, making their edges more prominent or subtle, depending on your design needs. The following example demonstrates how to set the `line_width` for a shape.

```python3
# snippet_04_04.ipynb
from borb.pdf import Document, Page, PageLayout, SingleColumnLayout, Shape, PDF

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Shape
l.append_layout_element(
    Shape(
        coordinates=[
            (0.0, 0.0),
            (75.0, 0.0),
            (100.0, 100.0),
            (25.0, 100.0),
            (0.0, 0.0),
        ],
        line_width=2,
    )
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/04/ipynb/snippet_04_04.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Shape with a thicker outline](img/snippet_04_04.png)

`line_width` sets the stroke thickness in points. This example uses two points.

## 4.5 Using the Convenience Methods on `Shape`

The `Shape` class in `borb` provides several convenience methods that simplify the manipulation and transformation of shapes. These methods allow you to easily adjust the orientation, size, and smoothness of shapes, enhancing their flexibility and usability in your PDF documents. Here’s a brief overview of these methods:

- **`mirror_vertically`**: This method flips the shape along the vertical axis, creating a mirrored version of the original shape. It is useful for creating symmetrical designs or reflections.

- **`mirror_horizontally`**: Similar to `mirror_vertically`, this method flips the shape along the horizontal axis. It can be used to create mirrored effects or adjust the orientation of a shape.

- **`rotate`**: This method rotates the shape by a specified angle. It allows you to change the orientation of the shape, which can be useful for aligning it with other elements or creating dynamic layouts.

- **`scale_by_factor`**: This method scales the shape by a given factor, either enlarging or reducing its size proportionally. It is helpful for adjusting the size of a shape to fit within a specific area or to emphasize certain elements.

- **`scale_to_fit`**: This method scales the shape to fit within a specified width and height, maintaining its aspect ratio. It ensures that the shape fits perfectly within a designated space without distortion.

- **`smooth`**: This method uses Chaikin's algorithm to smoothen the polygons of the shape, creating a more refined and less angular appearance. It is ideal for enhancing the aesthetics of polygonal shapes by softening their edges.

These convenience methods make it easier to manipulate shapes in `borb`, allowing you to create complex and visually appealing designs with minimal effort.

```python
# snippet_04_05.ipynb
from borb.pdf import Document, LineArt, Page, PageLayout, PDF, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Shape
l.append_layout_element(LineArt.six_pointed_star().smooth())

# Write the PDF
PDF.write(what=d, where_to="output.pdf")
```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/04/ipynb/snippet_04_05.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Transformed line-art shape](img/snippet_04_05.png)

The example combines two transformations. `scale_to_fit(size=(width, height))` fits an element into a box and preserves its proportions.

## 4.6 `ProgressBar` and `ProgressSquare`

You can visually represent progress in `borb` using `ProgressBar` and `ProgressSquare`. These elements are ideal for displaying completion status in reports, dashboards, or any document that benefits from progress visualization. This section will guide you through using both `ProgressBar` and `ProgressSquare`.

### 4.6.1 Using `ProgressBar`

The `ProgressBar` class provides a linear representation of progress, which is commonly used in various applications to indicate task completion. Here’s how you can add a `ProgressBar` to your PDF:

```python3
# snippet_04_06.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, ProgressBar, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Shape
l.append_layout_element(
    ProgressBar(value=40,
                max_value=100,
                size=(100, 15))
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/04/ipynb/snippet_04_06.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Horizontal progress bar](img/snippet_04_06.png)

The bar shows the ratio of `value` to `max_value`.

### 4.6.2 Using `ProgressSquare`

For a more modern and stylish representation, you can use `ProgressSquare`, which provides a square-shaped progress indicator. Here’s how to add a `ProgressSquare` to your PDF:

```python3
# snippet_04_07.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, ProgressSquare, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Shape
l.append_layout_element(
    ProgressSquare(value=40,
                max_value=100,
                width=32)
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/04/ipynb/snippet_04_07.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Square progress indicator](img/snippet_04_07.png)

Use `ProgressSquare` when you need the same ratio to fit in a square.

## 4.7 Using `Map`

Start with a map of the contiguous United States. Give all states a neutral fill, highlight Texas by name, and fit the map in a 200-point square without changing its aspect ratio.

```python3
# snippet_04_08.ipynb
from borb.pdf import (
    Document,
    MapOfTheContiguousUnitedStatesOfAmerica,
    Page,
    PageLayout,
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

# Add a Shape
l.append_layout_element(
    MapOfTheContiguousUnitedStatesOfAmerica(
        fill_color=X11Color.LIGHT_GRAY, stroke_color=X11Color.WHITE, line_width=0.1
    )
    .set_fill_color(fill_color=X11Color.YELLOW_MUNSELL, name="Texas")
    .scale_to_fit(size=(200, 200))
)

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/04/ipynb/snippet_04_08.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Map of the contiguous United States with Texas highlighted](img/snippet_04_08.png)

Use `set_fill_color` to highlight a named region and `set_stroke_color` to change its outline. Region names vary by map.

## Section Recap

- **Specifying a Shape by Hand**:
  - `Shape`: Define custom shapes by specifying `(x, y)` coordinates.
  - `append_layout_element`: Integrates the shape into the PDF's content flow.
- **Using `LineArt`**:
  - `LineArt`: Provides predefined shapes for quick integration.
  - `LineArt.six_pointed_star()`: Example of adding a predefined shape.
- **Setting `fill_color` and `stroke_color`**:
  - `fill_color`: Sets the interior color of a shape.
  - `stroke_color`: Sets the outline color of a shape.
- **Setting `line_width`**:
  - `line_width`: Controls the thickness of a shape's outline.
- **Convenience Methods on `Shape`**:
  - `mirror_vertically`: Flips the shape along the vertical axis.
  - `mirror_horizontally`: Flips the shape along the horizontal axis.
  - `rotate`: Rotates the shape by a specified angle.
  - `scale_by_factor`: Scales the shape by a given factor.
  - `scale_to_fit`: Scales the shape to fit within specified dimensions.
  - `smooth`: Uses Chaikin's algorithm to smoothen polygons.
- **`ProgressBar` and `ProgressSquare`**:
  - `ProgressBar`: Linear representation of progress.
  - `ProgressSquare`: Square-shaped progress indicator.
- **Using `Map`**:
  - `Map`: Integrates geographical maps into PDF documents.
  - `set_fill_color`: Sets the fill color of a specific region.
  - `set_stroke_color`: Sets the stroke color of a specific region.
