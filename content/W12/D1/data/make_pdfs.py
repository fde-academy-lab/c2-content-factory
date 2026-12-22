"""Turn three policy documents into PDFs, so the loading notebook has real PDFs to read."""
import re
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

HERE = Path(__file__).parent
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
pdfmetrics.registerFont(TTFont("DV", FONT))
pdfmetrics.registerFont(TTFont("DVB", FONT.replace("Sans.ttf", "Sans-Bold.ttf")))
H1 = ParagraphStyle("h1", fontName="DVB", fontSize=17, leading=21, spaceAfter=6)
H2 = ParagraphStyle("h2", fontName="DVB", fontSize=12, leading=15, spaceBefore=10, spaceAfter=4)
P = ParagraphStyle("p", fontName="DV", fontSize=10.5, leading=15, spaceAfter=7)


def build(md_name, pdf_name):
    story, table = [], []
    for block in (HERE / "policies" / md_name).read_text().split("\n\n"):
        lines = block.strip().splitlines()
        if lines and lines[0].startswith("|"):
            rows = [[c.strip() for c in l.strip("|").split("|")] for l in lines if not set(l) <= set("|-")]
            t = Table(rows, hAlign="LEFT")
            t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "DV", 9), ("FONT", (0, 0), (-1, 0), "DVB", 9),
                                   ("GRID", (0, 0), (-1, -1), 0.4, "#999999")]))
            story += [t, Spacer(1, 8)]
            continue
        text = " ".join(lines)
        if text.startswith("# "):
            story.append(Paragraph(text[2:], H1))
        elif text.startswith("## "):
            story.append(Paragraph(text[3:], H2))
        elif text:
            story.append(Paragraph(re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text), P))
    SimpleDocTemplate(str(HERE / "pdfs" / pdf_name), pagesize=A4, leftMargin=22 * mm, rightMargin=22 * mm,
                      topMargin=20 * mm, bottomMargin=20 * mm, title=pdf_name[:-4]).build(story)


for md, pdf in [("01_card_disputes.md", "card_disputes_policy.pdf"), ("03_fixed_deposits.md", "fixed_deposits_policy.pdf"),
                ("04_digital_payments.md", "digital_payments_policy.pdf")]:
    build(md, pdf)
print(sorted(p.name for p in (HERE / "pdfs").iterdir()))
