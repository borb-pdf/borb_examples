# borb in action

![](img/undraw_growth_curve.png)

Learn to create PDFs, work with existing documents, and extract their content with [borb](https://github.com/borb-pdf/borb). Start with a one-page PDF or jump straight to the task you need. The examples assume you know some Python, not that you've read the PDF specification.

## Get started

Create a virtual environment and install the latest release of borb:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade borb
```

On Windows PowerShell, activate the environment with `.\.venv\Scripts\Activate.ps1`. For the image and font chapters, install the optional dependencies:

```bash
python -m pip install --upgrade 'borb[image,text]'
```

Run the first example in [Hello World](01/README.md). You can copy a complete example into a Python file or open its notebook in Colab. Short fragments explain a step and are not separate scripts. Unless noted, examples write their output in the current directory. API, desktop-capture, and add-on examples list their extra requirements where they're introduced. The [borb repository](https://github.com/borb-pdf/borb#-license) explains the library's AGPL and commercial licensing.

## Chapters

| Chapter | What you'll do |
| --- | --- |
| [1. Hello World](01/README.md) | Create a document, add a page, and write your first PDF. |
| [2. Text](02/README.md) | Choose fonts and control alignment, spacing, borders, and color. |
| [3. Images](03/README.md) | Add images, barcodes, QR codes, charts, and equations. |
| [4. Shapes](04/README.md) | Draw paths, progress indicators, and maps. |
| [5. Forms](05/README.md) | Add text boxes, lists, buttons, and checkboxes. |
| [6. Lists and tables](06/README.md) | Group content and choose a table layout. |
| [7. SmartArt](07/README.md) | Present lists and processes as diagrams. |
| [8. Page layout](08/README.md) | Arrange elements in columns or position them directly. |
| [9. Templates](09/README.md) | Start with a slideshow, a reusable A4 layout, a résumé, or an invoice. |
| [10. Showcases](10/README.md) | Build an invoice and sample tickets from start to finish. |
| [11. Existing PDFs](11/README.md) | Read metadata, extract content, and split or merge documents. |
| [12. Add-ons](12/README.md) | See which features require separate add-ons and what you can do with core borb. |

## About the author

![Joris Schellekens](img/jsc_portrait.jpg)

I'm Joris Schellekens, the author of this book and of borb. I spent most of my career as a software engineer and architect. I started in C++ and Java and came to Python later.

I love mathematical optimization and graph theory. I never thought I'd write a library for PDFs, but here we are. It's often been as satisfying as it's been difficult.

## Acknowledgments

This book would not have been possible without Bruno Lowagie. A sincere thank you to the king of PDF.

Thank you as well to Daphne, Dietrich, Benoit, Michael, Diane, and Aleks. You've helped me out tremendously.

![Joris Schellekens's signature](img/jsc_signature.png)
