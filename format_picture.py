#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Generate a framed preview of the first page of a PDF."""

import argparse
import pathlib
import subprocess
import tempfile

from PIL import Image, ImageOps


def format_picture(
    pdf_file: pathlib.Path,
    png_file: pathlib.Path,
    full_page: bool = False,
) -> None:
    """
    Render the first page at 512 DPI and save it with a one-pixel black border.

    :param pdf_file: PDF to render.
    :param png_file: Destination PNG file.
    :param full_page: Whether to keep the entire page instead of its top half.
    """
    with tempfile.TemporaryDirectory() as directory:
        rendered_file = pathlib.Path(directory) / "page.png"

        # Render only the first page (without changing its aspect ratio).
        subprocess.run(
            [
                "gs",
                "-dSAFER",
                "-dBATCH",
                "-dNOPAUSE",
                "-dQUIET",
                "-sDEVICE=png16m",
                "-r512",
                "-dTextAlphaBits=4",
                "-dGraphicsAlphaBits=4",
                "-dFirstPage=1",
                "-dLastPage=1",
                f"-sOutputFile={rendered_file}",
                str(pdf_file.resolve()),
            ],
            check=True,
        )

        with Image.open(rendered_file) as image:
            # Show only the top half by default, as in the original examples.
            if not full_page:
                preview = image.crop((0, 0, image.width, image.height // 2))
            else:
                preview = image.copy()

            # Frame the cropped image, rather than covering its edge pixels.
            ImageOps.expand(preview, border=1, fill="black").save(png_file)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf_file", type=pathlib.Path)
    parser.add_argument("png_file", type=pathlib.Path)
    parser.add_argument("--full-page", action="store_true")
    args = parser.parse_args()
    format_picture(
        pdf_file=args.pdf_file,
        png_file=args.png_file,
        full_page=args.full_page,
    )
