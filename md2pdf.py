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
                margin: 2cm 2cm 3cm 2cm;
                @frame footer {{
                    -pdf-frame-content: footerContent;
                    bottom: 1cm;
                    margin-left: 2cm;
                    margin-right: 2cm;
                    height: 1cm;
                }}
            }}
            body {{ 
                font-family: 'Latin Modern Roman', 'Computer Modern', 'Times New Roman', serif; 
                margin: 0; 
                font-size: 9pt; 
                line-height: 1.4;
            }}
            h1, h2, h3, h4, h5, h6 {{ 
                color: #2c3e50; 
                font-family: 'Latin Modern Roman', 'Computer Modern', 'Times New Roman', serif;
                margin-top: 1em;
                margin-bottom: 0.5em;
            }}
            h1 {{ font-size: 18pt; page-break-before: always; }}
            h1:first-of-type {{ page-break-before: avoid; }}
            h2 {{ font-size: 14pt; }}
            h3 {{ font-size: 11pt; }}
            pre, code {{ 
                background: #f4f4f4; 
                border-radius: 4px; 
                padding: 2px 4px; 
                font-family: 'Latin Modern Mono', 'Computer Modern Typewriter', 'Courier New', monospace;
                font-size: 8pt;
            }}
            pre {{ padding: 10px; overflow-x: auto; }}
            table {{ 
                border-collapse: collapse; 
                width: 100%; 
                margin: 1em 0;
            }}
            th, td {{ 
                border: 1px solid #ccc; 
                padding: 6px 12px; 
                text-align: left;
            }}
            th {{ background-color: #f0f0f0; font-weight: bold; }}
            blockquote {{ 
                color: #555; 
                border-left: 4px solid #ccc; 
                margin: 1em 0; 
                padding-left: 1em;
                font-style: italic;
            }}
            .toc {{
                margin-bottom: 2em;
            }}
            .toc h1 {{
                font-size: 20pt;
                margin-bottom: 1em;
            }}
            .toc ul {{
                list-style-type: none;
                padding-left: 0;
            }}
            .toc li {{
                margin: 0.5em 0;
                padding-left: 1em;
            }}
            .toc a {{
                text-decoration: none;
                color: #2c3e50;
            }}
            .toc a:hover {{
                text-decoration: underline;
            }}
        </style>
    </head>
    <body>
        {html}
        
        <div id="footerContent">
            <div style="text-align: center; font-size: 10pt; color: #666;">
                Page <pdf:pagenumber /> of <pdf:pagecount />
            </div>
        </div>
    </body>
    </html>
    """

    # Convert HTML to PDF using xhtml2pdf
    with open(output_pdf, "wb") as pdf_file:
        pisa_status = pisa.CreatePDF(html_content, dest=pdf_file)

    if pisa_status.err:
        print("Error: PDF generation failed.")
        return False
    else:
        print(f"Successfully converted {input_md} to {output_pdf}")
        return True


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python md2pdf.py <input.md> <output.pdf>")
        sys.exit(1)

    input_md = sys.argv[1]
    output_pdf = sys.argv[2]

    if not os.path.exists(input_md):
        print(f"Error: Input file '{input_md}' does not exist.")
        sys.exit(1)

    success = md_to_pdf(input_md, output_pdf)
    sys.exit(0 if success else 1)
