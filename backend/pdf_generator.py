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
    
    # 1. Replace smart quotes and dashes to standard ASCII equivalents
    replacements = {
        '“': '"', '”': '"', '‘': "'", '’': "'",
        '—': '-', '–': '-', '…': '...', '•': '*',
        '\u200b': '', '\xa0': ' '
    }
    for search, replace in replacements.items():
        text = text.replace(search, replace)
        
    # 2. Force strictly to latin-1 to avoid ANY FPDF font errors (replaces emojis with ?)
    text = text.encode('latin-1', errors='replace').decode('latin-1')
    
    # 3. Convert markdown to HTML
    html = markdown.markdown(text)
    
    # 4. Clean up HTML for FPDF compatibility
    html = html.replace('<strong>', '<b>').replace('</strong>', '</b>')
    html = html.replace('<em>', '<i>').replace('</em>', '</i>')
    
    # 5. FPDF sometimes fails on <hr /> if not formatted exactly as <hr>
    html = html.replace('<hr />', '<hr>').replace('<hr/>', '<hr>')
    
    # Write HTML to PDF
    pdf.write_html(html)
    
    return bytes(pdf.output())
