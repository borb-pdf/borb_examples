# Coding Exercises 3 | Images 🖼️

## Exercise 1
### Multiple Choice:
Which parameter is used to specify the dimensions of an image in a borb PDF document?

- [ ] `image_size`
- [ ] `dimensions`
- [ ] `size`
- [ ] `scale`

<details>
<summary>Click here to view the solution</summary>

- [ ] `image_size`
- [ ] `dimensions`
- [x] `size`
- [ ] `scale`

The `size` parameter is used to specify the dimensions of an image in a borb PDF document.

</details>

## Exercise 2
### Multiple Choice:
When adding an image to a PDF document in borb, which parameter is used to specify the source of the image, whether it's a URL, a local file path, or a PIL image?
- [ ] `image_source`
- [ ] `source_path`
- [ ] `bytes_path_pil_image_or_url`
- [ ] `image_location`

<details>
<summary>Click here to view the solution</summary>

- [ ] `image_source`
- [ ] `source_path`
- [x] `bytes_path_pil_image_or_url`
- [ ] `image_location`

The `bytes_path_pil_image_or_url` parameter is used to specify the source of the image, whether it's a URL, a local file path, or a PIL image, when adding an image to a PDF document in borb.

</details>

## Exercise 3
### Multiple Choice:
Which method would you use to flip a shape along the horizontal axis in borb?

- [ ] `flip_horizontally`
- [ ] `mirror_horizontally`
- [ ] `invert_horizontally`
- [ ] `reflect_horizontally`

<details>
<summary>Click here to view the solution</summary>

- [ ] `flip_horizontal`
- [x] `mirror_horizontally`
- [ ] `invert_horizontal`
- [ ] `reflect_horizontal`

The `mirror_horizontally` method is used to mirror a shape along the horizontal axis in borb.

</details>

## Exercise 4
### Multiple Choice:
Which class searches for a photo using the Unsplash API?

- [ ] `Image`
- [ ] `Unsplash`
- [ ] `Screenshot`
- [ ] `Emoji`

<details>
<summary>Click here to view the solution</summary>

- [ ] `Image`
- [x] `Unsplash`
- [ ] `Screenshot`
- [ ] `Emoji`

`Unsplash` searches for a photo using the API key in your environment. Passing a known URL to `Image` does not use this API.

</details>

## Exercise 5
### Multiple Choice:
You are tasked with adding a barcode to a PDF document that represents an ISBN-13 number for a newly published book. Which of the following is the correct format for the barcode_data to ensure it accurately represents an ISBN-13?

- [ ] `barcode_data="978-3-16-148410-0"`
- [ ] `barcode_data="9783161484100"`
- [ ] `barcode_data="978.3.16.148410.0"`
- [ ] `barcode_data="9.783.161.484.100"`

<details>
<summary>Click here to view the solution</summary>

- [ ] `barcode_data="978-3-16-148410-0"`
- [x] `barcode_data="9783161484100"`
- [ ] `barcode_data="978.3.16.148410.0"`
- [ ] `barcode_data="9.783.161.484.100"`

The correct format for the `barcode_data` to represent an ISBN-13 is a 13-digit number without hyphens, such as `"9783161484100"`.
</details>

## Exercise 6
### Multiple Choice:
Another tool generated an illustration and gave you its PNG bytes. Which class adds those bytes to a PDF?
- [ ] `Image`
- [ ] `Unsplash`
- [ ] `Screenshot`
- [ ] `Barcode`

<details>
<summary>Click here to view the solution</summary>

- [x] `Image`
- [ ] `Unsplash`
- [ ] `Screenshot`
- [ ] `Barcode`

`Image` accepts existing PNG or JPEG bytes. The other tool is responsible for generating them.

</details>

## Exercise 7
### Multiple Choice:
In the `Equation` class, which parameter is used to specify the size of the equation text?
- [ ] `text_size`
- [ ] `font_size`
- [ ] `equation_size`
- [ ] `latex_size`

<details>
<summary>Click here to view the solution</summary>

- [ ] `text_size`
- [x] `font_size`
- [ ] `equation_size`
- [ ] `latex_size`

The `font_size` parameter is used to specify the size of the equation text in the `Equation` class.

</details>

## Exercise 8
### Multiple Choice:
Which of the following is NOT a parameter of the `Avatar` class in borb?

- [ ] `background_circle_color`
- [ ] `clothing_type`
- [ ] `eye_type`
- [ ] `chart_type`

<details>
<summary>Click here to view the solution</summary>

- [ ] `background_circle_color`
- [ ] `clothing_type`
- [ ] `eye_type`
- [x] `chart_type`

`chart_type` is not a parameter of the Avatar class in borb.

</details>

## Exercise 9
### Multiple Choice:
When adding a QR code to a PDF document in borb, which parameter would you use to specify whether the QR code should be a regular or micro type?
- [ ] `qr_code_size`
- [ ] `qr_code_format`
- [ ] `qr_code_type`
- [ ] `qr_code_version`

<details>
<summary>Click here to view the solution</summary>

- [ ] `qr_code_size`
- [ ] `qr_code_format`
- [x] `qr_code_type`
- [ ] `qr_code_version`

The `qr_code_type` parameter is used to specify whether the QR code should be a regular or micro type in borb.

</details>

## Exercise 10
### Multiple Choice:
In borb, which class is used to add a line chart to a PDF document?

- [ ] `LineArt`
- [ ] `Chart`
- [ ] `Graph`
- [ ] `Plot`

<details>
<summary>Click here to view the solution</summary>

- [ ] `LineArt`
- [x] `Chart`
- [ ] `Graph`
- [ ] `Plot`

The `Chart` class is used to add a line chart to a PDF document in borb.

</details>
