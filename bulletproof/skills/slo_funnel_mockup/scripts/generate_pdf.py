"""
Generate SLO Funnel Mockup PDF from HTML template.

Usage:
    uv run python skills/slo_funnel_mockup/scripts/generate_pdf.py --input <html_file> --output <pdf_file>

The HTML file should be customized from the template at:
    skills/slo_funnel_mockup/references/template.html
"""

import argparse
import weasyprint
import fitz

def generate_pdf(input_html: str, output_pdf: str):
    """Generate PDF from HTML file."""
    with open(input_html, 'r') as f:
        html = f.read()
    
    pdf_bytes = weasyprint.HTML(string=html).write_pdf()
    with open(output_pdf, 'wb') as f:
        f.write(pdf_bytes)
    
    # Verify
    doc = fitz.open(output_pdf)
    print(f"PDF generated: {output_pdf}")
    print(f"Pages: {doc.page_count}")
    print(f"Size: {round(len(pdf_bytes) / 1024)}KB")
    for i in range(min(doc.page_count, 3)):
        text = doc[i].get_text()[:100].replace('\n', ' | ')
        print(f"  P{i+1}: {text}")
    doc.close()

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True, help='Path to HTML file')
    parser.add_argument('--output', required=True, help='Path for output PDF')
    args = parser.parse_args()
    generate_pdf(args.input, args.output)
