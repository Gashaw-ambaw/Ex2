"""Tests of the summary PDF (F4, UC-10 s7): Hebrew and English text, titles, right-to-left alignment."""
from app.summary_pdf import right_to_left, summary_pdf

HEBREW = "תקציר קצר על OOP.\n\nירושה ו-Polymorphism\nמחלקה יורשת פעולות ושדות, למשל class Dog(Animal)."


def test_pdf_bytes_tc80():
    data = summary_pdf(HEBREW)
    assert data.startswith(b"%PDF") and len(data) > 1000


def test_pdf_of_english_text_tc80():
    assert summary_pdf("A recap.\n\nTopic one\nThe paragraph.").startswith(b"%PDF")


def test_right_to_left_by_first_letter_tc80():
    assert right_to_left("ירושה ו-Polymorphism")
    assert right_to_left("3. ירושה")  # Digits and marks are skipped.
    assert not right_to_left("Polymorphism ו-ירושה")
    assert not right_to_left("123 !")
