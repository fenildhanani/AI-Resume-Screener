from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


OUT_DIR = __file__.replace("improve_resume.py", "")
DOCX_PATH = OUT_DIR + "Fenil_Dhanani_Resume_Improved.docx"
PDF_PATH = OUT_DIR + "Fenil_Dhanani_Resume_Improved.pdf"
TXT_PATH = OUT_DIR + "Fenil_Dhanani_Resume_Improved.txt"


def set_docx_margins(section):
    section.top_margin = Inches(0.45)
    section.bottom_margin = Inches(0.45)
    section.left_margin = Inches(0.55)
    section.right_margin = Inches(0.55)


def add_docx_heading(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(5)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text.upper())
    run.bold = True
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(31, 78, 121)
    return p


def add_docx_bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.left_indent = Inches(0.18)
    p.paragraph_format.first_line_indent = Inches(-0.12)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(text)
    r.font.size = Pt(9)
    return p


def create_docx():
    doc = Document()
    set_docx_margins(doc.sections[0])
    styles = doc.styles
    styles["Normal"].font.name = "Arial"
    styles["Normal"].font.size = Pt(9)
    styles["Normal"].paragraph_format.space_after = Pt(0)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_after = Pt(1)
    r = title.add_run("FENIL DHANANI BHARATBHAI")
    r.bold = True
    r.font.name = "Arial"
    r.font.size = Pt(16)
    r.font.color.rgb = RGBColor(31, 78, 121)

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.paragraph_format.space_after = Pt(1)
    r = subtitle.add_run("Aspiring Data Scientist | Machine Learning | Python | SQL")
    r.bold = True
    r.font.size = Pt(9)

    contact = doc.add_paragraph()
    contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    contact.paragraph_format.space_after = Pt(2)
    r = contact.add_run(
        "fenildhanani28@gmail.com | 9313802161 | Surat, Gujarat\n"
        "github.com/fenildhanani | linkedin.com/in/fenil-dhanani614018362"
    )
    r.font.size = Pt(8.5)

    add_docx_heading(doc, "Professional Summary")
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run(
        "MCA student specializing in Artificial Intelligence, Machine Learning, and Data Science, "
        "with hands-on experience building end-to-end Python projects from data preparation and exploratory "
        "analysis through model training and evaluation. Skilled in SQL, statistical analysis, feature "
        "engineering, data visualization, and developing practical ML applications. Seeking a Data Scientist "
        "or Machine Learning role to solve real-world business problems."
    )
    r.font.size = Pt(9)

    add_docx_heading(doc, "Technical Skills")
    skills = [
        ("Programming & Data", "Python, SQL, Pandas, NumPy"),
        ("Machine Learning", "Scikit-learn, Logistic Regression, KNN, Gaussian Naive Bayes"),
        ("Visualization & BI", "Matplotlib, Seaborn, Power BI, Excel"),
        ("Development", "Flask, Streamlit, HTML, CSS"),
        ("Tools & Concepts", "Supabase, Git, GitHub, Data Structures and Algorithms, Data Cleaning"),
    ]
    for label, values in skills:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(f"{label}: ")
        r.bold = True
        r.font.size = Pt(9)
        r = p.add_run(values)
        r.font.size = Pt(9)

    add_docx_heading(doc, "Technical Projects")
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.keep_with_next = True
    r = p.add_run("Loan Approval Prediction System")
    r.bold = True
    r.font.size = Pt(9)
    r = p.add_run(" | 2026")
    r.font.size = Pt(9)
    add_docx_bullet(doc, "Built an end-to-end machine learning classifier to predict loan approval outcomes using applicant income, credit score, DTI ratio, and employment status.")
    add_docx_bullet(doc, "Performed missing-value imputation, categorical encoding, EDA, log transformation, and polynomial feature engineering to prepare and improve model inputs.")
    add_docx_bullet(doc, "Trained and compared Logistic Regression, KNN, and Gaussian Naive Bayes models using accuracy, precision, recall, F1-score, and confusion matrices.")

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.keep_with_next = True
    r = p.add_run("SnapClass - AI Attendance System")
    r.bold = True
    r.font.size = Pt(9)
    r = p.add_run(" | 2026")
    r.font.size = Pt(9)
    add_docx_bullet(doc, "Developed a Streamlit-based attendance application with separate teacher and student portals for face-recognition attendance.")
    add_docx_bullet(doc, "Integrated dlib, Librosa, and Resemblyzer for face and voice identification, QR-code enrollment, bcrypt-secured authentication, and Supabase storage.")

    add_docx_heading(doc, "Education")
    p = doc.add_paragraph()
    p.paragraph_format.keep_with_next = True
    r = p.add_run("Ajeenkya DY Patil University")
    r.bold = True
    r.font.size = Pt(9)
    r = p.add_run(" | MCA, Artificial Intelligence & Machine Learning / Data Science | 2025-2027")
    r.font.size = Pt(9)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run("Vivekanand College for Advanced Computer and Information Science")
    r.bold = True
    r.font.size = Pt(9)
    r = p.add_run(" | BCA | 2025 | 59.6%")
    r.font.size = Pt(9)
    add_docx_bullet(doc, "Class XII - Akshar Jyoti High School | 2022 | 72.5%")
    add_docx_bullet(doc, "Class X - Akshar Jyoti High School | 2020 | 53.7%")

    add_docx_heading(doc, "Certifications")
    add_docx_bullet(doc, "Introduction to Python - Infosys | August 2026-September 2026")
    add_docx_bullet(doc, "Generative AI & LLMs - Sunstone School of Technology | February 2026")

    add_docx_heading(doc, "Additional Strength")
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run("Solved 110+ data structures and algorithms problems on LeetCode, with experience evaluating time and space complexity.")
    r.font.size = Pt(9)

    doc.save(DOCX_PATH)


def create_txt():
    text = """FENIL DHANANI BHARATBHAI
Aspiring Data Scientist | Machine Learning | Python | SQL
fenildhanani28@gmail.com | 9313802161 | Surat, Gujarat
github.com/fenildhanani | linkedin.com/in/fenil-dhanani614018362

PROFESSIONAL SUMMARY
MCA student specializing in Artificial Intelligence, Machine Learning, and Data Science, with hands-on experience building end-to-end Python projects from data preparation and exploratory analysis through model training and evaluation. Skilled in SQL, statistical analysis, feature engineering, data visualization, and developing practical ML applications. Seeking a Data Scientist or Machine Learning role to solve real-world business problems.

TECHNICAL SKILLS
Programming & Data: Python, SQL, Pandas, NumPy
Machine Learning: Scikit-learn, Logistic Regression, KNN, Gaussian Naive Bayes
Visualization & BI: Matplotlib, Seaborn, Power BI, Excel
Development: Flask, Streamlit, HTML, CSS
Tools & Concepts: Supabase, Git, GitHub, Data Structures and Algorithms, Data Cleaning

TECHNICAL PROJECTS
Loan Approval Prediction System | 2026
- Built an end-to-end machine learning classifier to predict loan approval outcomes using applicant income, credit score, DTI ratio, and employment status.
- Performed missing-value imputation, categorical encoding, EDA, log transformation, and polynomial feature engineering to prepare and improve model inputs.
- Trained and compared Logistic Regression, KNN, and Gaussian Naive Bayes models using accuracy, precision, recall, F1-score, and confusion matrices.

SnapClass - AI Attendance System | 2026
- Developed a Streamlit-based attendance application with separate teacher and student portals for face-recognition attendance.
- Integrated dlib, Librosa, and Resemblyzer for face and voice identification, QR-code enrollment, bcrypt-secured authentication, and Supabase storage.

EDUCATION
Ajeenkya DY Patil University | MCA, Artificial Intelligence & Machine Learning / Data Science | 2025-2027
Vivekanand College for Advanced Computer and Information Science | BCA | 2025 | 59.6%
Akshar Jyoti High School | Class XII | 2022 | 72.5%
Akshar Jyoti High School | Class X | 2020 | 53.7%

CERTIFICATIONS
Introduction to Python - Infosys | August 2026-September 2026
Generative AI & LLMs - Sunstone School of Technology | February 2026

ADDITIONAL STRENGTH
Solved 110+ data structures and algorithms problems on LeetCode, with experience evaluating time and space complexity.
"""
    with open(TXT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


def create_pdf():
    doc = SimpleDocTemplate(
        PDF_PATH,
        pagesize=A4,
        rightMargin=0.55 * inch,
        leftMargin=0.55 * inch,
        topMargin=0.42 * inch,
        bottomMargin=0.42 * inch,
        title="Fenil Dhanani Resume",
        author="Fenil Dhanani Bharatbhai",
    )
    styles = getSampleSampleStyleSheet() if False else getSampleStyleSheet()
    name_style = ParagraphStyle(
        "Name", parent=styles["Normal"], fontName="Helvetica-Bold",
        fontSize=15.5, leading=18, alignment=1, textColor=colors.HexColor("#1F4E79"),
        spaceAfter=1,
    )
    subtitle_style = ParagraphStyle(
        "Subtitle", parent=styles["Normal"], fontName="Helvetica-Bold",
        fontSize=8.8, leading=10.5, alignment=1, spaceAfter=1,
    )
    contact_style = ParagraphStyle(
        "Contact", parent=styles["Normal"], fontName="Helvetica",
        fontSize=8.2, leading=9.7, alignment=1, textColor=colors.HexColor("#333333"),
        spaceAfter=4,
    )
    heading_style = ParagraphStyle(
        "Heading", parent=styles["Heading2"], fontName="Helvetica-Bold",
        fontSize=9.3, leading=11, textColor=colors.HexColor("#1F4E79"),
        spaceBefore=5, spaceAfter=2,
    )
    body_style = ParagraphStyle(
        "Body", parent=styles["Normal"], fontName="Helvetica",
        fontSize=8.6, leading=10.2, spaceAfter=1,
    )
    bullet_style = ParagraphStyle(
        "Bullet", parent=body_style, leftIndent=10, firstLineIndent=-7,
        bulletIndent=2, leading=9.6, spaceAfter=0.7,
    )
    project_style = ParagraphStyle(
        "Project", parent=body_style, fontName="Helvetica-Bold",
        leading=10.2, spaceBefore=1.5, spaceAfter=1,
    )

    story = [
        Paragraph("FENIL DHANANI BHARATBHAI", name_style),
        Paragraph("Aspiring Data Scientist | Machine Learning | Python | SQL", subtitle_style),
        Paragraph(
            "fenildhanani28@gmail.com | 9313802161 | Surat, Gujarat<br/>"
            "github.com/fenildhanani | linkedin.com/in/fenil-dhanani614018362",
            contact_style,
        ),
        Paragraph("PROFESSIONAL SUMMARY", heading_style),
        Paragraph(
            "MCA student specializing in Artificial Intelligence, Machine Learning, and Data Science, "
            "with hands-on experience building end-to-end Python projects from data preparation and exploratory "
            "analysis through model training and evaluation. Skilled in SQL, statistical analysis, feature "
            "engineering, data visualization, and developing practical ML applications. Seeking a Data Scientist "
            "or Machine Learning role to solve real-world business problems.",
            body_style,
        ),
        Paragraph("TECHNICAL SKILLS", heading_style),
    ]

    skills = [
        ("Programming & Data", "Python, SQL, Pandas, NumPy"),
        ("Machine Learning", "Scikit-learn, Logistic Regression, KNN, Gaussian Naive Bayes"),
        ("Visualization & BI", "Matplotlib, Seaborn, Power BI, Excel"),
        ("Development", "Flask, Streamlit, HTML, CSS"),
        ("Tools & Concepts", "Supabase, Git, GitHub, Data Structures and Algorithms, Data Cleaning"),
    ]
    for label, values in skills:
        story.append(Paragraph(f"<b>{label}:</b> {values}", body_style))

    story.append(Paragraph("TECHNICAL PROJECTS", heading_style))
    story.append(Paragraph("Loan Approval Prediction System | 2026", project_style))
    story.append(Paragraph(
        "Built an end-to-end machine learning classifier to predict loan approval outcomes using applicant income, credit score, DTI ratio, and employment status.",
        bullet_style, bulletText="•",
    ))
    story.append(Paragraph(
        "Performed missing-value imputation, categorical encoding, EDA, log transformation, and polynomial feature engineering to prepare and improve model inputs.",
        bullet_style, bulletText="•",
    ))
    story.append(Paragraph(
        "Trained and compared Logistic Regression, KNN, and Gaussian Naive Bayes models using accuracy, precision, recall, F1-score, and confusion matrices.",
        bullet_style, bulletText="•",
    ))

    story.append(Paragraph("SnapClass - AI Attendance System | 2026", project_style))
    story.append(Paragraph(
        "Developed a Streamlit-based attendance application with separate teacher and student portals for face-recognition attendance.",
        bullet_style, bulletText="•",
    ))
    story.append(Paragraph(
        "Integrated dlib, Librosa, and Resemblyzer for face and voice identification, QR-code enrollment, bcrypt-secured authentication, and Supabase storage.",
        bullet_style, bulletText="•",
    ))

    story.append(Paragraph("EDUCATION", heading_style))
    story.append(Paragraph(
        "<b>Ajeenkya DY Patil University</b> | MCA, Artificial Intelligence &amp; Machine Learning / Data Science | 2025-2027",
        body_style,
    ))
    story.append(Paragraph(
        "<b>Vivekanand College for Advanced Computer and Information Science</b> | BCA | 2025 | 59.6%",
        body_style,
    ))
    story.append(Paragraph("Class XII - Akshar Jyoti High School | 2022 | 72.5%", bullet_style, bulletText="•"))
    story.append(Paragraph("Class X - Akshar Jyoti High School | 2020 | 53.7%", bullet_style, bulletText="•"))

    story.append(Paragraph("CERTIFICATIONS", heading_style))
    story.append(Paragraph(
        "Introduction to Python - Infosys | August 2026-September 2026",
        bullet_style, bulletText="•",
    ))
    story.append(Paragraph(
        "Generative AI &amp; LLMs - Sunstone School of Technology | February 2026",
        bullet_style, bulletText="•",
    ))

    story.append(Paragraph("ADDITIONAL STRENGTH", heading_style))
    story.append(Paragraph(
        "Solved 110+ data structures and algorithms problems on LeetCode, with experience evaluating time and space complexity.",
        body_style,
    ))

    doc.build(story)


if __name__ == "__main__":
    create_docx()
    create_pdf()
    create_txt()
    print(DOCX_PATH)
    print(PDF_PATH)
    print(TXT_PATH)
