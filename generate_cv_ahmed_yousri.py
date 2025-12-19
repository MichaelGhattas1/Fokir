from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


def set_page_margins(section, top=0.65, bottom=0.65, left=0.7, right=0.7):
    section.top_margin = Inches(top)
    section.bottom_margin = Inches(bottom)
    section.left_margin = Inches(left)
    section.right_margin = Inches(right)


def set_run_font(run, name="Calibri", size=11, bold=None, italic=None, color=None):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color is not None:
        run.font.color.rgb = color


def add_paragraph_bottom_border(paragraph, color_hex="BFBFBF", size=6, space=1):
    p = paragraph._p
    pPr = p.get_or_add_pPr()
    pBdr = pPr.find(qn("w:pBdr"))
    if pBdr is None:
        pBdr = OxmlElement("w:pBdr")
        pPr.append(pBdr)

    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(size))
    bottom.set(qn("w:space"), str(space))
    bottom.set(qn("w:color"), color_hex)
    pBdr.append(bottom)


def add_heading(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    set_run_font(run, size=12.5, bold=True, color=RGBColor(0x1F, 0x4E, 0x79))
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(5)
    add_paragraph_bottom_border(p, color_hex="D9D9D9", size=6)
    return p


def add_bullets(doc, items, indent_left=0.22, space_after=0):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.left_indent = Inches(indent_left)
        p.paragraph_format.space_after = Pt(space_after)
        run = p.add_run(item)
        set_run_font(run, size=10.75)


def add_experience_entry(doc, company, location, role, bullets, current=False):
    # Company line
    p1 = doc.add_paragraph()
    r1 = p1.add_run(company)
    set_run_font(r1, size=11.25, bold=True)
    r2 = p1.add_run(f" — {location}")
    set_run_font(r2, size=11.25, italic=True, color=RGBColor(0x4F, 0x4F, 0x4F))
    p1.paragraph_format.space_before = Pt(2)
    p1.paragraph_format.space_after = Pt(0)

    # Role line
    p2 = doc.add_paragraph()
    role_text = role + (" (Current)" if current else "")
    r3 = p2.add_run(role_text)
    set_run_font(r3, size=11, bold=True, color=RGBColor(0x1F, 0x4E, 0x79))
    p2.paragraph_format.space_before = Pt(1)
    p2.paragraph_format.space_after = Pt(3)

    add_bullets(doc, bullets, indent_left=0.28, space_after=0)


def build_docx(path_out):
    doc = Document()
    section = doc.sections[0]
    set_page_margins(section)

    # Base style
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    normal.font.size = Pt(11)

    # Header (2 columns)
    table = doc.add_table(rows=1, cols=2)
    table.autofit = True
    left, right = table.rows[0].cells

    pL1 = left.paragraphs[0]
    pL1.paragraph_format.space_after = Pt(2)
    pL1.paragraph_format.space_before = Pt(0)
    pL1.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = pL1.add_run("Ahmed Yousri Mohamed")
    set_run_font(r, size=22, bold=True, color=RGBColor(0x1F, 0x4E, 0x79))

    pL2 = left.add_paragraph()
    pL2.paragraph_format.space_before = Pt(0)
    pL2.paragraph_format.space_after = Pt(0)
    r = pL2.add_run("Public Relations | Customer Service | Administration")
    set_run_font(r, size=11.5, color=RGBColor(0x2F, 0x2F, 0x2F))

    pR = right.paragraphs[0]
    pR.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    pR.paragraph_format.space_after = Pt(0)
    pR.paragraph_format.space_before = Pt(0)

    for line in [
        "Giza, Egypt",
        "01111158847 | 01285277921",
        "ahmedrawash34@gmail.com",
    ]:
        pr = right.add_paragraph()
        pr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        pr.paragraph_format.space_before = Pt(0)
        pr.paragraph_format.space_after = Pt(0)
        rr = pr.add_run(line)
        set_run_font(rr, size=10.5, color=RGBColor(0x4F, 0x4F, 0x4F))

    # Spacer + divider
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(6)
    spacer.paragraph_format.space_after = Pt(2)
    add_paragraph_bottom_border(spacer, color_hex="BFBFBF", size=10)

    # Professional Summary
    add_heading(doc, "Professional Summary")
    p = doc.add_paragraph(
        "Results-oriented professional with experience in public relations, customer service, administration, "
        "and client coordination across diplomatic, tourism, medical, and entertainment sectors. Strong "
        "communicator with proven ability to resolve issues, manage stakeholders, and support daily operations "
        "in fast-paced environments."
    )
    p.paragraph_format.space_after = Pt(4)

    # Core Skills (2-column table)
    add_heading(doc, "Core Skills")
    skills = [
        "Public Relations & Client Communication",
        "Customer Service & Problem Resolution",
        "Administrative & Office Management",
        "Event Coordination & Scheduling",
        "HR Support (Recruitment, Payroll, Attendance)",
        "Decision Making & Team Coordination",
        "Microsoft Office (Word, Excel, PowerPoint)",
    ]

    skills_table = doc.add_table(rows=1, cols=2)
    skills_table.autofit = True
    left_cell, right_cell = skills_table.rows[0].cells

    left_items = skills[: (len(skills) + 1) // 2]
    right_items = skills[(len(skills) + 1) // 2 :]

    for item in left_items:
        p = left_cell.add_paragraph(style="List Bullet")
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.left_indent = Inches(0.15)
        run = p.add_run(item)
        set_run_font(run, size=10.75)

    for item in right_items:
        p = right_cell.add_paragraph(style="List Bullet")
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.left_indent = Inches(0.15)
        run = p.add_run(item)
        set_run_font(run, size=10.75)

    doc.add_paragraph().paragraph_format.space_after = Pt(2)

    # Professional Experience
    add_heading(doc, "Professional Experience")

    add_experience_entry(
        doc,
        company="Royal Thai Embassy",
        location="Cairo, Egypt",
        role="Public Relations Officer",
        bullets=[
            "Manage public relations activities at the Consular Office.",
            "Respond to public inquiries and provide accurate information.",
            "Support consular and administrative operations.",
            "Maintain records and official documentation.",
        ],
        current=True,
    )

    add_experience_entry(
        doc,
        company="KidZania Cairo",
        location="Cairo, Egypt",
        role="Customer Service Coordinator",
        bullets=[
            "Resolved customer issues through face-to-face and call center channels.",
            "Managed team attendance records and payroll documentation.",
            "Conducted interviews and supported recruitment processes.",
            "Trained new team members and ensured service quality.",
        ],
    )

    add_experience_entry(
        doc,
        company="Teby Group (Tourism Company)",
        location="Egypt",
        role="Domestic Tourism Officer / Tour Guide",
        bullets=[
            "Organized and coordinated domestic tourism programs across Egypt.",
            "Explained tour programs and ensured customer satisfaction.",
            "Coordinated trip logistics and schedules.",
        ],
    )

    add_experience_entry(
        doc,
        company="Lammtara Company (Medical Equipment)",
        location="Egypt",
        role="Sales & Installation Representative",
        bullets=[
            "Installed and sold medical equipment for ambulances and hospital emergency departments.",
            "Provided technical explanations and after-sales support.",
        ],
    )

    add_experience_entry(
        doc,
        company="Ad’s More Advertising Company",
        location="Egypt",
        role="Client Relations Coordinator",
        bullets=[
            "Coordinated communication between clients and the company.",
            "Scheduled meetings and followed up on client inquiries.",
            "Supported advertising and marketing operations.",
        ],
    )

    # Education
    add_heading(doc, "Education")
    p = doc.add_paragraph()
    r = p.add_run("Bachelor of Commerce (English Section)")
    set_run_font(r, size=11, bold=True)
    p.paragraph_format.space_after = Pt(0)

    p2 = doc.add_paragraph()
    r2 = p2.add_run("Cairo University — 2013")
    set_run_font(r2, size=10.75, color=RGBColor(0x4F, 0x4F, 0x4F))
    p2.paragraph_format.space_after = Pt(4)

    # Languages
    add_heading(doc, "Languages")
    add_bullets(doc, ["Arabic: Native", "English: Basic to Intermediate"], indent_left=0.25)

    # Job Interests
    add_heading(doc, "Job Interests")
    add_bullets(
        doc,
        [
            "Public Relations",
            "Administration / General Management",
            "Human Resources (HR)",
            "Customer Service",
            "Field Operations",
        ],
        indent_left=0.25,
    )

    doc.save(path_out)


if __name__ == "__main__":
    build_docx("/workspace/Ahmed_Yousri_Mohamed_CV.docx")
