from fpdf import FPDF
import markdown
import re

class PDF(FPDF):
    def __init__(self, title):
        super().__init__()
        self.doc_title = title
        
    def header(self):
        self.set_font("Helvetica", 'B', 18)
        self.set_text_color(30, 58, 138) # Dark blue
        self.cell(0, 10, self.doc_title, border=0, ln=1, align='C')
        self.set_draw_color(200, 200, 200)
        self.line(10, 22, 200, 22)
        self.ln(15)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def generate_pdf_bytes(text: str, title: str) -> bytes:
    pdf = PDF(title)
    pdf.add_page()
    pdf.set_font("Helvetica", size=11)
    
    # Pre-process text to handle unicode characters that FPDF's default font doesn't like
    text = text.replace('—', '-').replace('–', '-').replace('•', '*')
    text = text.replace('"', '"').replace('"', '"').replace("'", "'").replace("'", "'")
    
    # Convert markdown to HTML
    html = markdown.markdown(text)
    
    # Clean up HTML for FPDF compatibility (fpdf2 write_html supports basic tags)
    html = html.replace('<strong>', '<b>').replace('</strong>', '</b>')
    html = html.replace('<em>', '<i>').replace('</em>', '</i>')
    
    # Write HTML to PDF
    pdf.write_html(html)
    
    return bytes(pdf.output())
