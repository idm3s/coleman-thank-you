"""Build the 'Coleman Spring 2026 Thank You' Word document from Sam's draft."""
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

OUT = Path.home() / "Desktop" / "Coleman-Thank-You" / "Coleman Spring 2026 Thank You.docx"

LETTER = (
    "Mr Goleman Coads, boy did you script a wonderful weekend. I am so struck by not only "
    "how great you, your house, your wonderful cat, and your work+life hustle all look. But "
    "also how great it all felt to be apart of. The music was beyond my comprehension, it "
    "was truly something I am so thankful you brought me out to because I just only want to "
    "have more experiences like it. What a setting, what a story as well. I mean I still "
    "cannot get over the fact that we saw Billy String's Ambulance! Of course another "
    "Coleman Honda Pilot Classic. The Taco beezy, the Js, the soil conversations, the farmer "
    "conversations. The belties. My gosh the belties. Me getting my first Anderdad "
    "experience, and despite my inability to understand the nuance it did not stop me from "
    "continuing. Much like the back master bathroom suite idea. Which if you are blowing "
    "the whole thing open in the back you have to make the stash room currently into "
    "something you like. But I am glad I put enough energy out there that Mercer came around "
    "to mentioning it as well. It is just fun to dream and play with and we btoh appreciate "
    "you being steady enough to allow that.\n\n"
    "But the day with the rearranging and the outdoor work was probably the highlight of my "
    "vacation life in 2026. It got be grounded, away from the screens, computer stayed in "
    "the ground. Got out in the dirt and just kept going. Even with a maroon fanny pack you "
    "were kind enough to take me as a woodsman. And even though I may have broken the country "
    "seal. Although I tried to bring the city disease to the frolicking meadows. The doordash "
    "to get Marinara, which you most likely had somewhere if we looked hard enough, but of "
    "course. You still were patient with that.\n\n"
    "Brother I am so happy for you and so proud (if I can be). Your willingness to call out "
    "potential fault, see weakenss, has always been a strong suit. But you have the ability "
    "to see it so quikcly, call it out quickly, and an ability to bounce back. Brother it is "
    "impressive. You process a lot of information and want to do it perfectly. So I think "
    "it is impressive when you take the radical acceptance approach. that is the most "
    "fruitful way.\n\n"
    "Lastly it was so much fun with you and Mercer. From the salt gun to the debate, from "
    "the field to the mother freaking cauliflower and that bolognese. Gonna have to scamper "
    "back into town just for that. But thank you so much my man. It was just so much fun. "
    "And so the slow down i needed. It was such a privledge for Bodo to allow me in her "
    "domain and you for me into your abode. Slept easy the two nights brother because it is "
    "a wonderful place. The only thing we will have to do is go to belties a little later "
    "even if it is busy, and get a piece for me at the SShop down the road. Therefore I can "
    "do the bingus as well lol. I am sure I will be seeing you soon, and who knowns maybe "
    "bring one or two more who would love to be a bit more country as well."
)

doc = Document()

# Page margins
for section in doc.sections:
    section.left_margin = Inches(1.1)
    section.right_margin = Inches(1.1)
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)

# Default body font
style = doc.styles["Normal"]
style.font.name = "Georgia"
style.font.size = Pt(12)

# Title
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run("Coleman Spring 2026 Thank You")
run.bold = True
run.font.size = Pt(20)
run.font.name = "Georgia"
run.font.color.rgb = RGBColor(0x3B, 0x2F, 0x1E)  # warm dark brown

# Subtitle / dateline
sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
sub_run = sub.add_run("Draft — April 2026")
sub_run.italic = True
sub_run.font.size = Pt(11)
sub_run.font.color.rgb = RGBColor(0x7A, 0x6A, 0x52)

doc.add_paragraph()  # spacer

# Editorial note
note = doc.add_paragraph()
note_run = note.add_run("Note to self: make this grammatically flow.")
note_run.italic = True
note_run.font.size = Pt(10)
note_run.font.color.rgb = RGBColor(0x7A, 0x6A, 0x52)

doc.add_paragraph()  # spacer

# Salutation
salutation = doc.add_paragraph()
sal_run = salutation.add_run("Mr. Coleman,")
sal_run.bold = True
sal_run.font.size = Pt(13)

# Body paragraphs
for para_text in LETTER.split("\n\n"):
    p = doc.add_paragraph(para_text)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.first_line_indent = Inches(0.3)
    p.paragraph_format.line_spacing = 1.4

# Sign-off
doc.add_paragraph()
signoff = doc.add_paragraph()
signoff.alignment = WD_ALIGN_PARAGRAPH.LEFT
so_run = signoff.add_run("With gratitude,\nSam")
so_run.italic = True
so_run.font.size = Pt(12)

doc.save(OUT)
print(f"Saved: {OUT}")
print(f"Size: {OUT.stat().st_size:,} bytes")
