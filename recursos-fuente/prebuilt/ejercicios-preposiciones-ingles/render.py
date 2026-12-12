import asyncio, os
SITE = os.environ.get("SITE") == "1"
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page()
        await pg.goto("file:///home/claude/prepositions-site.html" if SITE else "file:///home/claude/prepositions.html")
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(500)
        foot = '<div style="width:100%;font-family:Helvetica,Arial,sans-serif;font-size:7.5pt;color:#1E2A3A;padding:0 13mm;display:flex;justify-content:space-between;-webkit-print-color-adjust:exact;"><span style="font-weight:700;letter-spacing:.12em;color:#1F6F96">REAL ENGLISH WITH ROB</span><span>' + ("profedeenglish.com" if SITE else "Prepositions pack") + ' &nbsp;·&nbsp; <span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'
        await pg.pdf(path="/home/claude/prepositions.pdf", format="A4", print_background=True, prefer_css_page_size=True,
                     display_header_footer=True, header_template="<span></span>", footer_template=foot)
        await b.close()
asyncio.run(main())

# cream underlay so the margins match the page background
from pypdf import PdfReader, PdfWriter, PageObject, Transformation
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
c = canvas.Canvas("/home/claude/bg.pdf", pagesize=A4)
c.setFillColorRGB(0xF4/255, 0xEF/255, 0xE5/255); c.rect(0, 0, A4[0], A4[1], stroke=0, fill=1); c.save()
bg = PdfReader("/home/claude/bg.pdf").pages[0]
r = PdfReader("/home/claude/prepositions.pdf"); w = PdfWriter()
for pg in r.pages:
    new = PageObject.create_blank_page(width=pg.mediabox.width, height=pg.mediabox.height)
    new.merge_page(bg); new.merge_page(pg); w.add_page(new)
w.add_metadata({"/Title": "Prepositions: from, for, with, to, about, by | Real English With Rob", "/Author": "Rob Tyson"})
w.write("/home/claude/ejercicios-preposiciones-ingles.pdf" if SITE else "/home/claude/Prepositions-Real-English-With-Rob.pdf")
