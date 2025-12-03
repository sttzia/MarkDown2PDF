# Markdown to PDF Converter

This project provides a Python script to convert Markdown files to PDF with basic formatting.

## Features

- Converts Markdown (`.md`) files to PDF
- Supports headers, tables, code blocks, blockquotes, and more
- No external system dependencies required (pure Python solution)

## Requirements

- Python 3.7 or higher
- The following Python packages (see `requirements.txt`):
  - markdown
  - xhtml2pdf

## Installation

1. (Recommended) Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

> **Note:** All other required packages (including indirect dependencies) will be installed automatically by pip when you install from `requirements.txt`.

## Usage

To convert a Markdown file to PDF, run:

```powershell
python md2pdf.py <input_markdown_file.md> <output_pdf_file.pdf>
```

Replace `<input_markdown_file.md>` with the path to your Markdown file, and `<output_pdf_file.pdf>` with the desired output PDF filename.

## PDF Output Formatting

- The generated PDF uses **A4 page size** with **2cm margins** on all sides.
- The main font is **Computer Modern** (the classic LaTeX font family) for a professional, academic look.
- The default font size is **12pt** for the main text.
- Headings, code, and blockquotes are styled for clarity and readability.

## Notes

- The script uses `markdown` to convert Markdown to HTML and `xhtml2pdf` to convert HTML to PDF.
- For best results, use simple Markdown and basic tables/styles.
- If you see warnings from `xhtml2pdf`, they can usually be ignored if the PDF is generated correctly.
