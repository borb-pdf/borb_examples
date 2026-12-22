# 9. Creating documents with templates

![Illustration of building a page from components](img/undraw_building_websites.png)

Use a template when the document has a familiar structure. The template supplies the layout; you supply the content.

The image slide, chart, resume and invoice examples use image support. Install `borb[image]` before running them. The resume also needs internet access for the contact icons downloaded by the template.

## 9.0 `DocumentLayout` hierarchy

```mermaid
---
config:
  theme: redux
---
graph TD
    DocumentLayout
    Slideshow --> DocumentLayout
    A4Portrait --> DocumentLayout
    A4PortraitResume --> DocumentLayout
    A4PortraitInvoice --> DocumentLayout

    %% Define classes
    classDef gray fill:#ccc,stroke:#999,stroke-width:1px;
    classDef highlight fill:#F1CD2E,stroke:#999,stroke-width:2px;

    %% Assign classes
    class DocumentLayout highlight;
    class Slideshow,A4Portrait,A4PortraitResume,A4PortraitInvoice gray;

```

## 9.1 Using `Slideshow`

Use `Slideshow` for a PDF with one slide per page. This example draws a simple route with Pillow, then places it beside the slide text.

```python
# snippet_09_01.ipynb
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw

from borb.pdf import Slideshow

with TemporaryDirectory() as directory:
    image_path = Path(directory) / "route.png"
    with Image.new("RGB", (480, 300), "#e8f4f8") as image:
        draw = ImageDraw.Draw(image)
        points = [(70, 224), (238, 100), (398, 188)]
        draw.line(points, fill="#145b73", width=10)
        for x, y in points:
            draw.ellipse((x - 12, y - 12, x + 12, y + 12), fill="#145b73")
        image.save(image_path)

    (
        Slideshow()
        .append_image_and_text(
            path_or_url=image_path,
            text="The route connects three stops along the coast.",
            title="A day by the sea",
        )
        .save("coastal-route.pdf")
    )

```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/09/ipynb/snippet_09_01.ipynb)

![Landscape slide with a coastal route diagram and text](img/snippet_09_01.png)

For a chart instead of a picture, pass the values and the matching labels to `append_pie_chart_and_text()`.

```python
# snippet_09_02.ipynb
from borb.pdf import Lipsum, Slideshow

(
    Slideshow()
    .append_pie_chart_and_text(
        text=Lipsum.generate_lorem_ipsum(500),
        title=Lipsum.generate_lorem_ipsum(50),
        xs=[20.0, 30, 40], ys=["Lorem", "Ipsum", "Dolor"], y_label="Fruit",
    )
).save("output.pdf")


```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/09/ipynb/snippet_09_02.ipynb)

![Slide with a pie chart and accompanying text](img/snippet_09_02.png)

### 9.1.1 Key Methods in `Slideshow`

Choose an append method for the content you want on a new slide:

- `append_avatar`
- `append_avatar_and_text`
- `append_barchart`
- `append_barchart_and_text`
- `append_big_number`
- `append_big_number_and_text`
- `append_blank`
- `append_code_snippet`
- `append_code_snippet_and_text`
- `append_image`
- `append_image_and_text`
- `append_line_chart`
- `append_line_chart_and_text`
- `append_map_of_europe`
- `append_map_of_europe_and_text`
- `append_map_of_the_contiguous_united_states`
- `append_map_of_the_contiguous_united_states_and_text`
- `append_map_of_the_united_states`
- `append_map_of_the_united_states_and_text`
- `append_map_of_the_world`
- `append_map_of_the_world_and_text`
- `append_ordered_list`
- `append_ordered_list_and_text`
- `append_pie_chart`
- `append_pie_chart_and_text`
- `append_qr_code`
- `append_qr_code_and_text`
- `append_quote`
- `append_quote_and_text`
- `append_section_title`
- `append_single_column_of_text`
- `append_table`
- `append_table_and_text`
- `append_title`
- `append_two_columns_of_text`
- `append_unordered_list`
- `append_unordered_list_and_text`

## 9.2 Using `A4Portrait`

Use `A4Portrait` for a report or handout. Unlike a slideshow, its sections flow down the page. For example, put the summary in a single column and the findings and next steps side by side.

```python
# snippet_09_05.ipynb
from borb.pdf import A4Portrait

(
    A4Portrait()
    .append_section_title("Quarterly report")
    .append_single_column_of_text(
        "We shipped the reporting dashboard and ran a pilot with three teams."
    )
    .append_two_columns_of_text(
        text_left="What worked: setup took less than ten minutes.",
        text_right="Next step: add a CSV export and invite more pilot teams.",
    )
    .save("quarterly-report.pdf")
)
```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/09/ipynb/snippet_09_05.ipynb)

![A4 portrait report with a summary and two columns](img/snippet_09_05.png)

### 9.2.1 Key methods in `A4Portrait`

- `append_section_title()` starts a section with a heading.
- `append_single_column_of_text()` places text across the available width.
- `append_two_columns_of_text()` puts two blocks of text side by side.
- `append_ordered_list()` and `append_unordered_list()` add numbered or bulleted items.
- `save()` writes the assembled report to a PDF.

## 9.3 Using `A4PortraitResume`

Set the contact details with the `set_…()` methods, then append one entry for each job, language, skill or award. This example uses fictional contact details and a generated placeholder image.

```python
# snippet_09_03.ipynb
from pathlib import Path

from PIL import Image, ImageDraw

from borb.pdf import A4PortraitResume

with Image.new("RGB", (160, 160), "#e8f4f8") as portrait:
    ImageDraw.Draw(portrait).text((65, 73), "AJ", fill="#145b73")
    portrait.save("alex-profile.png")

(
    A4PortraitResume()
    .set_name("Alex Johnson")
    .set_about_me(
        "I'm a passionate problem solver and technology enthusiast. I enjoy tackling challenges, building innovative solutions, and playing strategy games in my spare time."
    )
    .set_picture(Path("alex-profile.png"))
    .append_honors_or_award("Employee of the Year - TechInnovate")
    .append_honors_or_award("Hackathon Winner - CodeFest 2023")
    .append_honors_or_award("Published in TechWorld Magazine")
    .append_language_and_proficiency("English", 5)
    .append_language_and_proficiency("Spanish", 4)
    .append_language_and_proficiency("German", 2)
    .append_language_and_proficiency("Mandarin", 1)
    .append_skill("3D Modeling")
    .append_skill("Digital Painting")
    .append_skill("Competitive Gaming")
    .set_email("alex.johnson@example.com")
    .set_linkedin("alexjohnson_fakelinkedin")
    .set_twitter("alex_fake_twitter")
    .set_phone_nr("+1 555 123 4567")
    .set_location("Springfield, USA")
    .append_work_experience(
        company="TechInnovate Inc.",
        from_date="January 2023",
        to_date="Present",
        description="Leading a team of software engineers to develop AI-driven solutions for the retail industry. Implemented key product features that boosted client satisfaction by 30%.",
        tags=["python", "machine learning", "team leadership"],
    )
    .append_work_experience(
        company="InnoSoft Solutions",
        from_date="July 2019",
        to_date="December 2022",
        description="Developed and optimized web applications, improving load times by 50%. Collaborated with cross-functional teams to deliver projects on time.",
        tags=["javascript", "react", "devops"],
    )
    .append_work_experience(
        company="CodeBase Tech",
        from_date="May 2017",
        to_date="June 2019",
        description="Built scalable backend systems for e-commerce platforms. Enhanced database efficiency, reducing query response times by 40%.",
        tags=["java", "sql", "cloud computing"],
    )
).save("output.pdf")

```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/09/ipynb/snippet_09_03.ipynb)

![Resume template layout with contact information and work experience](img/snippet_09_03.png)

### 9.3.1 Key Methods in `A4PortraitResume`

- **`set_name(name: str)`**: Sets the candidate's name on the resume. This will appear prominently at the top of the resume.
- **`set_email(email: str)`**: Sets the candidate's email address in the contact information section of the resume.
- **`set_linkedin(linkedin_url: str)`**: Adds a LinkedIn profile URL to the resume, displaying it as part of the contact details section.
- **`set_phone_nr(phone_nr: str)`**: Includes the candidate's phone number in the contact information section.
- **`set_location(location: str)`**: Adds the candidate's location (e.g., city, country) to the resume.
- **`set_twitter(twitter: str)`**: Sets the candidate's Twitter handle in the contact section of the resume.
- **`set_picture()`**: Set the profile image. Use a URL string for a remote image or a `Path` for a local file.
- **`set_about_me(about_me: str)`**: Adds a brief personal summary or "About Me" section to introduce the candidate's background.
- **`append_honors_or_award(honor_or_award: str)`**: Appends an honor or award to the honors and awards section of the resume.
- **`append_language_and_proficiency(language: str, proficiency_on_a_scale_of_1_to_5: int)`**: Adds a language and its proficiency level (on a scale of 1 to 5) to the languages section of the resume.
- **`append_skill(skill: str)`**: Adds a skill to the "Skills" section of the resume.
- **`append_work_experience(company: str, description: str, from_date: str, tags: typing.List[str], to_date: str)`**: Adds a work experience entry, including the company, job description, start and end dates, and tags to highlight key skills or technologies used.
- **`save(path: str)`**: Saves the generated resume to a specified file path in PDF format.

## 9.4 Using `A4PortraitInvoice`

Pass the invoice details, line items and totals to `A4PortraitInvoice`. The template lays them out; you still supply the amounts, taxes, discounts and final total. This example uses fixed dates and a generated logo.

```python
# snippet_09_04.ipynb
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageDraw

from borb.pdf import A4PortraitInvoice

with Image.new("RGB", (64, 64), "#145b73") as logo:
    ImageDraw.Draw(logo).text((13, 27), "ACME", fill="white")
    logo.save("invoice-logo.png")

invoice = (
    A4PortraitInvoice()
    .set_invoice_nr("INV-2025-001")
    .set_logo(Path("invoice-logo.png"))
    .set_date(datetime(2025, 3, 1))
    .set_due_date(datetime(2025, 3, 31))
    .set_currency_abbreviation("USD")
    .set_address("Company Name", "123 Business St", "New York, NY", "10001", "USA")
    .set_bill_to("Client Name", "456 Client Rd", "Los Angeles, CA", "90001", "USA")
    .append_item(
        amount=100.0, description="Consulting Services", quantity=2, unit_price=50.0
    )
    .set_subtotal(100.0)
    .set_taxes(10.0)
    .set_discounts(5.0)
    .set_total(105.0)
    .set_terms_and_conditions("Payment due within 30 days.")
)

invoice.save("invoice.pdf")

```

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/borb-pdf/borb_examples/blob/master/09/ipynb/snippet_09_04.ipynb)

![Invoice template with sender, recipient and line-item details](img/snippet_09_04.png)

### 9.4.1 Key Methods in `A4PortraitInvoice`

Set the invoice details before calling `save()`:

- **`set_invoice_nr(invoice_nr: str)`** – Set the invoice number.
- **`set_date(date: datetime.datetime)`** – Specify the invoice date.
- **`set_due_date(due_date: datetime.datetime)`** – Define the due date for payment.
- **`set_currency_abbreviation(currency: str)`** – Set the currency abbreviation (e.g., `"USD"`).
- **`set_address(name, street, city, postal_code, country)`** – Define the sender’s address.
- **`set_bill_to(name, street, city, postal_code, country)`** – Define the recipient’s billing address.
- **`set_ship_to(name, street, city, postal_code, country)`** – Define the shipping address (if different).
- **`append_item(amount, description, quantity, unit_price)`** – Add an itemized entry to the invoice.
- **`set_subtotal(subtotal: float)`** – Set the subtotal before taxes and discounts.
- **`set_taxes(taxes: float)`** – Define the tax amount.
- **`set_discounts(discounts: float)`** – Apply any discounts.
- **`set_total(total: float)`** – Specify the final total after taxes and discounts.
- **`set_terms_and_conditions(terms: str)`** – Include payment terms and conditions.
- **`save(path: str)`** – Save the invoice as a PDF file.

## 9.5 Chapter recap

- Use `Slideshow` to add one slide at a time.
- Use `A4Portrait` to assemble a report from reusable sections.
- Use `A4PortraitResume` or `A4PortraitInvoice` when you have structured data for those document types.
- Use a page layout directly when you need more control over individual elements.

Try the [chapter exercises](EXERCISES_09.md) to check which template methods you’d use.
