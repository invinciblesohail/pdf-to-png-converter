# PDF to PNG Converter

A simple Python program that converts PDF files into PNG images using [PyMuPDF (fitz)](https://pymupdf.readthedocs.io/).

## Features
- Converts each page of a PDF into a high-quality PNG image.
- Saves output as `page_1.png`, `page_2.png`, ... in the working directory.
- No external tools (Poppler, etc.) required.

## Requirements
- Python 3.8+
- Install dependencies:
  ```bash
  pip install pymupdf

## Usage
1. Place your PDF file in the project folder (e.g., filename.pdf).
2. Run the script:
```bash
    python pdfconverter_toImage.py
```

## Example Output
```
    page_1.png
    page_2.png
    page_3.png
