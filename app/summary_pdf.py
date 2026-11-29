"""Makes the lecture summary into a PDF file (F4, UC-10 s7), with Hebrew right to left.
fpdf2 shapes the text; the Noto fonts in app/fonts hold the Hebrew and the Latin letters."""
from pathlib import Path

from fpdf import FPDF

from app.summaries import summary_parts

FONTS = Path(__file__).parent / "fonts"


def right_to_left(text):
    """True when the first letter is Hebrew (like dir="auto" on the page)."""
    for char in text:
        if "֐" <= char <= "׿":
            return True
        if char.isalpha():
            return False
    return False


def summary_pdf(text):
    """The stored summary as PDF bytes: titles larger, each paragraph aligned by its language."""
    pdf = FPDF()
    pdf.add_page()
    pdf.add_font("hebrew", fname=str(FONTS / "NotoSansHebrew-Regular.ttf"))
    pdf.add_font("latin", fname=str(FONTS / "NotoSans-Regular.ttf"))
    pdf.set_font("hebrew", size=12)
    pdf.set_fallback_fonts(["latin"])
    pdf.set_text_shaping(True)
    for is_title, part in summary_parts(text):
        pdf.set_font_size(15 if is_title else 12)
        align = "R" if right_to_left(part) else "L"
        pdf.multi_cell(0, 8 if is_title else 6, part, align=align, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(2)
    return bytes(pdf.output())
