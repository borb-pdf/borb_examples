# 5. Working with Forms

![](img/undraw_fill_forms.png)

Forms are an essential part of document generation, allowing users to input data and interact with PDF documents dynamically. This guide explores the `FormField` class hierarchy, different types of form elements, and how to handle user input effectively.

## 5.1 The `FormField` class hierarchy

The `FormField` class hierarchy represents the different form elements available in the PDF library. Below is a visual representation of the hierarchy:

```mermaid
graph TD
    LayoutElement
    FormField --> LayoutElement
    TextBox --> FormField
    TextArea --> FormField
    CheckBox --> FormField
    DropDownList --> FormField
    CountryDropDownList --> DropDownList
    GenderDropDownList --> DropDownList
    Button --> FormField
    JavascriptButton --> Button

    %% Define classes
    classDef gray fill:#ccc,stroke:#999,stroke-width:1px;
    classDef highlight fill:#F1CD2E,stroke:#999,stroke-width:2px;

    %% Assign classes
    class LayoutElement highlight;
    class FormField,TextBox,TextArea,CheckBox,DropDownList,CountryDropDownList,GenderDropDownList,Button,JavascriptButton gray;
```

At the top level, `FormField` inherits from `LayoutElement`, meaning that all form elements are types of layout components. Various specialized elements extend `FormField`, including `TextBox`, `TextArea`, `CheckBox`, and `DropDownList`. The `DropDownList` itself has further specialized versions, such as `CountryDropDownList` and `GenderDropDownList`. Similarly, `Button` has a specialized variant, `JavascriptButton`.

## 5.2 Getting user input with `TextBox`

Use `TextBox` for a single line of input, such as a name. Give it a stable `field_name` when you need to identify the response later.

```python
# snippet_05_01.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, SingleColumnLayout, TextBox

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Paragraph
l.append_layout_element(TextBox(field_name="name"))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/05/ipynb/snippet_05_01.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Single-line text box](img/snippet_05_01.png)

## 5.3 Getting user input with `TextArea`

Use `TextArea` for multiline input, such as comments. Set `number_of_lines` to control how much room the field takes on the page.

```python
# snippet_05_02.ipynb
from borb.pdf import Document, Page, PageLayout, PDF, SingleColumnLayout, TextArea

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Paragraph
l.append_layout_element(TextArea(field_name="comments", number_of_lines=5))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/05/ipynb/snippet_05_02.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Multiline text area](img/snippet_05_02.png)

## 5.4 Getting user input with `DropDownList`

The `DropDownList` component allows users to select an option from a predefined list in a PDF form. This is useful for cases where the user must choose from a set of values, such as selecting a country, a category, or a preference. By default, `DropDownList` can be configured with various options and a default selection.

```python
# snippet_05_03.ipynb
from borb.pdf import Document, DropDownList, Page, PageLayout, PDF, SingleColumnLayout

d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Paragraph
l.append_layout_element(DropDownList(options=["Lorem", "Ipsum", "Dolor", "Sit", "Amet"]))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/05/ipynb/snippet_05_03.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Dropdown with a list of choices](img/snippet_05_03.png)

## 5.5 Using a pre-filled `DropDownList`

Pre-filled dropdown lists enhance user experience by providing commonly used values without requiring manual input. Two specialized versions of `DropDownList` include `CountryDropDownList` and `GenderDropDownList`.

### 5.5.1 Using `CountryDropDownList`

The `CountryDropDownList` component is a specialized version of `DropDownList` that contains a list of countries. This is particularly useful for generating PDF forms that require location-based data. Developers can configure it to preselect a default country based on user location or preferences.

```python
# snippet_05_04.ipynb
from borb.pdf import CountryDropDownList, Document, Page, PageLayout, PDF, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Paragraph
l.append_layout_element(CountryDropDownList())

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/05/ipynb/snippet_05_04.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Country dropdown](img/snippet_05_04.png)

### 5.5.2 Using `GenderDropDownList`

The `GenderDropDownList` is another specialized dropdown that provides a selection of gender options. It simplifies the process of gender selection in PDF forms and surveys. Custom options can be added to accommodate diverse gender identities.

```python
# snippet_05_05.ipynb
from borb.pdf import Document, GenderDropDownList, Page, PageLayout, PDF, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Paragraph
l.append_layout_element(GenderDropDownList())

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/05/ipynb/snippet_05_05.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Gender dropdown](img/snippet_05_05.png)

## 5.6 Adding a `Button`

A `Button` displays a clickable label. It does not submit or reset a form by itself; the next example attaches an action.

```python
# snippet_05_06.ipynb
from borb.pdf import Button, Document, Page, PageLayout, PDF, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Paragraph
l.append_layout_element(Button(text='Lorem'))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/05/ipynb/snippet_05_06.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Labeled button](img/snippet_05_06.png)

## 5.7 Adding a `JavascriptButton`

`JavascriptButton` takes both a label and the JavaScript to run when clicked. This example shows a local alert; it sends no data. Test it in a PDF viewer that supports document JavaScript. Some browser and mobile viewers ignore the action.

```python
# snippet_05_07.ipynb
from borb.pdf import Document, JavascriptButton, Page, PageLayout, PDF, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Paragraph
l.append_layout_element(JavascriptButton(javascript='app.alert("Hello from borb!")', text="Show message"))

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/05/ipynb/snippet_05_07.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![PDF button labeled Show message](img/snippet_05_07.png)

## 5.8 Adding a `CheckBox`

Use a `CheckBox` for an independent yes/no choice. Open the saved file in a viewer with PDF form support and click the box to try it.

```python
# snippet_05_08.ipynb
from borb.pdf import Document, CheckBox, Page, PageLayout, PDF, SingleColumnLayout

# Create an empty Document
d: Document = Document()

# Create an empty Page
p: Page = Page()
d.append_page(p)

# Create a PageLayout
l: PageLayout = SingleColumnLayout(p)

# Add a Paragraph
l.append_layout_element(CheckBox())

# Write the PDF
PDF.write(what=d, where_to="output.pdf")

```

<a href="https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/05/ipynb/snippet_05_08.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>

![Checkbox](img/snippet_05_08.png)

---

## 5.9 Section Recap:

- **`FormField` Class Hierarchy**:
  - Inherits from `LayoutElement`, making form elements part of the layout system.
  - Subclasses: `TextBox`, `TextArea`, `CheckBox`, `DropDownList`, and `Button`.
  - Specialized dropdowns: `CountryDropDownList` and `GenderDropDownList`.

- **Getting User Input**:
  - **`TextBox`**: Captures single-line text input (e.g., names, emails).
  - **`TextArea`**: Supports multi-line input for comments or messages.

- **Dropdown Lists**:
  - **`DropDownList`**: Provides a selection from predefined values.
  - **`CountryDropDownList`**: Pre-filled dropdown with country options.
  - **`GenderDropDownList`**: Pre-filled dropdown for gender selection.

- **Buttons**:
  - **`Button`**: Displays a labeled form control.
  - **`JavascriptButton`**: Executes JavaScript for enhanced interactivity.

- **Additional Form Elements**:
  - **`CheckBox`**: Allows users to select or deselect an option.

Try the [exercises](EXERCISES_05.md).
