import sys
import os
import markdown
from xhtml2pdf import pisa


def md_to_pdf(input_md, output_pdf):
    # Read Markdown file
    with open(input_md, "r", encoding="utf-8") as f:
        text = f.read()
    # Convert Markdown to HTML
    html = markdown.markdown(text, extensions=["extra", "codehilite", "toc"])
    # Add basic HTML structure for better styling
    html_content = f"""
    <html>
    <head>
        <meta charset='utf-8'>
        <style>
            @page {{
                size: A4;
                margin: 2cm;
            }}
            @font-face {{
                font-family: 'Computer Modern';
                src: local('CMU Serif'), local('Computer Modern'), url('https://cdn.jsdelivr.net/npm/computer-modern-web-font@1.0.0/fonts/serif/cmun-serif.woff') format('woff');
            }}
            body {{ font-family: 'Computer Modern', serif; margin: 0; font-size: 9pt; }}
            h1, h2, h3, h4, h5, h6 {{ color: #2c3e50; font-family: 'Computer Modern', serif; }}
            pre, code {{ background: #f4f4f4; border-radius: 4px; padding: 2px 4px; font-family: 'Computer Modern', monospace; }}
            table {{ border-collapse: collapse; width: 100%; }}
            th, td {{ border: 1px solid #ccc; padding: 6px 12px; }}
            blockquote {{ color: #555; border-left: 4px solid #ccc; margin: 1em 0; padding-left: 1em; }}
        </style>
    </head>
    <body>
    {html}
    </body>
    </html>
    """
    # Convert HTML to PDF using xhtml2pdf
    with open(output_pdf, "wb") as pdf_file:
        pisa_status = pisa.CreatePDF(html_content, dest=pdf_file)
    if pisa_status.err:
        print("Error: PDF generation failed.")
    else:
        print(f"Converted {input_md} to {output_pdf}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python md2pdf.py <input.md> <output.pdf>")
        sys.exit(1)
    input_md = sys.argv[1]
    output_pdf = sys.argv[2]
    if not os.path.exists(input_md):
        print(f"Input file {input_md} does not exist.")
        sys.exit(1)
    md_to_pdf(input_md, output_pdf)
