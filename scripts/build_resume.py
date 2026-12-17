"""Generate ATS-friendly PDF + DOCX resume for Fitzherbert LeGall IV."""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from reportlab.lib.colors import HexColor, black
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "public"
PDF_PATH = OUT_DIR / "Fitzherbert_Legall_Resume.pdf"
DOCX_PATH = OUT_DIR / "Fitzherbert_Legall_Resume.docx"

ACCENT = HexColor("#0c1d36")
MUTED = HexColor("#334155")
LINK = HexColor("#0f4c81")

CONTACT = {
    "name": "Fitzherbert LeGall IV",
    "location": "Houston, TX",
    "email": "herbylegall9@gmail.com",
    "phone": "(713) 907-0427",
    "portfolio": "https://www.briefed.dev/portfolio/",
    "linkedin": "https://linkedin.com/in/flegall100",
    "github": [
        ("github.com/romeoxt", "https://github.com/romeoxt"),
        ("github.com/flegall100", "https://github.com/flegall100"),
    ],
}

SUMMARY = (
    "Full-stack developer with 6+ years building scalable web applications across "
    "fintech, e-commerce, and SEO-driven platforms. Strong in software architecture, "
    "API design, backend integrations, automation, and application security, using "
    "React, Next.js, Node.js, Python, and AWS, with a focus on performant UX, "
    "defense-in-depth auth, and measurable business outcomes."
)

SKILLS = [
    (
        "Languages",
        "JavaScript, TypeScript, Python, Go (learning), SQL, Java, PHP, HTML5, CSS3",
    ),
    (
        "Frameworks & Libraries",
        "React, Next.js, Vue.js, Angular, Node.js, Express.js, Django, LangChain",
    ),
    (
        "Cloud, Data & Platforms",
        "AWS (Lambda, API Gateway, S3, EC2, RDS, CloudFront), Docker, PostgreSQL, "
        "MySQL, MongoDB, Redis, Firebase, Vercel",
    ),
    (
        "APIs, Auth & Security",
        "REST APIs, OAuth2, JWT, CSRF protection, CSP/Helmet, rate limiting, "
        "Mapbox, WordPress hardening, n8n, GitHub Actions, Postman, Sentry",
    ),
]

EXPERIENCE = [
    {
        "company": "Versa Creative",
        "location": "Houston, TX",
        "title": "Web Developer",
        "dates": "Oct 2025 – Present",
        "bullets": [
            "Own end-to-end delivery of multi-brand client sites: architecture decisions, "
            "theme/plugin configuration, custom JavaScript modules, and reusable component "
            "patterns across WordPress, Webflow, Divi, and Elementor.",
            "Build and maintain frontend integrations (forms, CRM/marketing hooks, analytics, "
            "and third-party APIs) so campaign pages ship with reliable data capture and "
            "tracking.",
            "Establish performance budgets with lazy loading, optimized media pipelines, and "
            "CSS/JS refinements; typical Lighthouse performance scores land at 90+.",
            "Harden client WordPress/Webflow stacks against common web attacks through plugin/theme "
            "patching, least-privilege admin access, secure forms, and security-header "
            "baselines as CMS exploits and credential stuffing continue to rise.",
            "Built an internal SaaS expense tracker to audit subscriptions and usage, then "
            "removed unused tools after cost analysis, cutting annual software spend by ~20%.",
            "Partner with design and marketing on QA and release cadence, routinely shipping "
            "5–8 production pages per sprint while keeping experiences accessible and easy to update.",
        ],
    },
    {
        "company": "Silk Worldwide LLC",
        "location": "Houston, TX",
        "title": "Frontend Developer",
        "dates": "Sep 2023 – Oct 2025",
        "bullets": [
            "Led development on the global e-commerce storefront, contributing to a ~25% "
            "sales increase over 12 months through UX, performance, and conversion improvements.",
            "Shipped responsive navigation and mobile-first refinements that added ~40,000 "
            "monthly mobile users and cut bounce rate by ~15%.",
            "Developed a Mapbox-powered location API integration to visualize nearby cell "
            "tower data from user geolocation on high-intent product pages.",
            "Drove SEO technical improvements that moved 5 key pages into Google’s top 5 "
            "and brought in ~10,000 organic visitors per month; supported launches that "
            "drew ~25,000 additional visitors in key periods.",
            "Hardened storefront auth/session handling and input validation to reduce "
            "account-takeover and injection risk on high-traffic paths.",
        ],
    },
    {
        "company": "Pixel Pier",
        "location": "Houston, TX",
        "title": "UI/UX Developer",
        "dates": "Sep 2020 – Feb 2023",
        "bullets": [
            "Led UI/UX and application development across IoT, fintech, and e-commerce clients.",
            "Built an Angular inventory management system with reusable components, validation, "
            "and RxJS/HTTP API integrations, helping the client bring tracking in-house and "
            "improve reporting efficiency by ~30%.",
            "Delivered a Vue.js employee performance/feedback platform that cut report "
            "generation time by ~40% and raised engagement by ~15%.",
            "Created a fintech analysis app with Python, JavaScript, and D3.js for interactive "
            "financial visualization.",
            "Engineered real-time order processing with AWS Lambda and API Gateway, improving "
            "processing speed by ~30% and reducing inventory sync errors by ~70%.",
        ],
    },
]

PROJECTS = [
    {
        "name": "Briefly (briefed.dev)",
        "subtitle": "AI-powered multi-provider email & calendar assistant",
        "url": "https://www.briefed.dev/",
        "bullets": [
            "Built a production AI assistant connecting Gmail and Google Calendar for "
            "real-time thread summarization, smart replies, and meeting scheduling.",
            "Used OpenAI GPT APIs with LangChain to extract intent, decisions, and action "
            "items, returning context-aware drafts for faster responses.",
            "Hardened the app with defense-in-depth controls: provider-isolated OAuth2, "
            "CSRF protection, Helmet/CSP headers, rate limiting, and secure sessions to "
            "reduce abuse, injection, and session-hijack risk.",
            "Orchestrated digests and task summaries with n8n workflows, cutting average "
            "inbox triage time by ~60%; stored communication metadata in PostgreSQL for "
            "engagement and turnaround analysis.",
        ],
    },
    {
        "name": "tools.briefed.dev",
        "subtitle": "Next.js monorepo of developer, SEO, and network utilities",
        "url": "https://tools.briefed.dev/",
        "bullets": [
            "Architected a TypeScript monorepo powering 50+ browser and network utilities "
            "for formatting, DNS/mail checks, SEO inspection, images, and documents.",
            "Implemented shared HTTP/DNS/TLS clients and tool workflows with clear "
            "privacy boundaries, with client-side processing where possible, public lookups only "
            "when required.",
            "Shipped production Next.js app with typed tool registry, category routing, "
            "and reusable UI primitives for fast iteration on new utilities.",
        ],
    },
]

EDUCATION = {
    "school": "University of Houston – Downtown",
    "location": "Houston, TX",
    "degree": "Bachelor of Science in Biotechnology",
}


def link(text: str, url: str) -> str:
    return f'<link href="{url}" color="#0f4c81"><u>{text}</u></link>'


def build_styles():
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="Name",
            fontName="Helvetica-Bold",
            fontSize=18,
            leading=22,
            textColor=ACCENT,
            spaceAfter=4,
        )
    )
    styles.add(
        ParagraphStyle(
            name="ContactLine",
            fontName="Helvetica",
            fontSize=10,
            leading=13,
            textColor=MUTED,
            spaceAfter=2,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Section",
            fontName="Helvetica-Bold",
            fontSize=11,
            leading=14,
            textColor=ACCENT,
            spaceBefore=10,
            spaceAfter=4,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Body",
            fontName="Helvetica",
            fontSize=10.5,
            leading=14,
            textColor=black,
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="JobHeader",
            fontName="Helvetica-Bold",
            fontSize=10.5,
            leading=13,
            textColor=black,
            spaceBefore=6,
            spaceAfter=1,
        )
    )
    styles.add(
        ParagraphStyle(
            name="JobMeta",
            fontName="Helvetica",
            fontSize=10,
            leading=12,
            textColor=MUTED,
            spaceAfter=3,
        )
    )
    styles.add(
        ParagraphStyle(
            name="ResumeBullet",
            fontName="Helvetica",
            fontSize=10.5,
            leading=13.5,
            textColor=black,
            leftIndent=12,
            bulletIndent=0,
            spaceAfter=2,
        )
    )
    styles.add(
        ParagraphStyle(
            name="SkillLine",
            fontName="Helvetica",
            fontSize=10.5,
            leading=13.5,
            textColor=black,
            spaceAfter=2,
        )
    )
    return styles


def section_rule():
    return HRFlowable(
        width="100%",
        thickness=0.8,
        color=ACCENT,
        spaceBefore=0,
        spaceAfter=4,
    )


def bullets(items, styles):
    flow = []
    for item in items:
        flow.append(Paragraph(f"- {item}", styles["ResumeBullet"]))
    return flow


def build_pdf():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(PDF_PATH),
        pagesize=letter,
        leftMargin=0.65 * inch,
        rightMargin=0.65 * inch,
        topMargin=0.55 * inch,
        bottomMargin=0.55 * inch,
        title="Fitzherbert LeGall IV - Resume",
        author="Fitzherbert LeGall IV",
        subject="Software Engineer / Full-Stack Developer Resume",
        creator="Portfolio resume builder",
    )
    styles = build_styles()
    story = []

    # Linear header
    story.append(Paragraph(CONTACT["name"], styles["Name"]))
    story.append(
        Paragraph(
            f'{CONTACT["location"]}  ·  {CONTACT["phone"]}  ·  '
            f'{link(CONTACT["email"], f"mailto:{CONTACT["email"]}")}',
            styles["ContactLine"],
        )
    )
    story.append(
        Paragraph(
            f'{link("Portfolio", CONTACT["portfolio"])}  ·  '
            f'{link("LinkedIn", CONTACT["linkedin"])}  ·  '
            f'{link(CONTACT["github"][0][0], CONTACT["github"][0][1])}  ·  '
            f'{link(CONTACT["github"][1][0], CONTACT["github"][1][1])}',
            styles["ContactLine"],
        )
    )
    story.append(Spacer(1, 6))

    # Summary
    story.append(Paragraph("PROFESSIONAL SUMMARY", styles["Section"]))
    story.append(section_rule())
    story.append(Paragraph(SUMMARY, styles["Body"]))

    # Skills directly below summary
    story.append(Paragraph("TECHNICAL SKILLS", styles["Section"]))
    story.append(section_rule())
    for label, value in SKILLS:
        story.append(
            Paragraph(f"<b>{label}:</b> {value}", styles["SkillLine"])
        )
    story.append(Spacer(1, 2))

    # Experience
    story.append(Paragraph("PROFESSIONAL EXPERIENCE", styles["Section"]))
    story.append(section_rule())
    for job in EXPERIENCE:
        block = [
            Paragraph(
                f'{job["title"]}  |  {job["company"]}  |  {job["location"]}',
                styles["JobHeader"],
            ),
            Paragraph(job["dates"], styles["JobMeta"]),
            *bullets(job["bullets"], styles),
        ]
        story.append(KeepTogether(block))

    # Projects
    story.append(Paragraph("PROJECT EXPERIENCE", styles["Section"]))
    story.append(section_rule())
    for project in PROJECTS:
        name = (
            link(project["name"], project["url"])
            if project.get("url")
            else project["name"]
        )
        header = f'{name} - {project["subtitle"]}'
        block = [
            Paragraph(header, styles["JobHeader"]),
            *bullets(project["bullets"], styles),
        ]
        story.append(KeepTogether(block))

    # Education last
    story.append(Paragraph("EDUCATION", styles["Section"]))
    story.append(section_rule())
    story.append(
        Paragraph(
            f'<b>{EDUCATION["degree"]}</b>  |  {EDUCATION["school"]}  |  '
            f'{EDUCATION["location"]}',
            styles["Body"],
        )
    )

    def add_page_number(canvas, doc_):
        canvas.saveState()
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(MUTED)
        canvas.drawCentredString(
            letter[0] / 2,
            0.35 * inch,
            f"Page {doc_.page}",
        )
        canvas.restoreState()

    doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)
    print(f"Wrote {PDF_PATH}")


def set_run_font(run, size=10.5, bold=False, color=None):
    run.font.name = "Calibri"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    run.font.size = Pt(size)
    run.bold = bold
    if color:
        run.font.color.rgb = color


def add_hyperlink(paragraph, text, url):
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )

    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    new_run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "0F4C81")
    rPr.append(color)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rPr.append(u)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), "21")  # 10.5pt
    rPr.append(sz)
    new_run.append(rPr)
    text_elem = OxmlElement("w:t")
    text_elem.text = text
    new_run.append(text_elem)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)


def build_docx():
    document = Document()
    for section in document.sections:
        section.top_margin = Inches(0.55)
        section.bottom_margin = Inches(0.55)
        section.left_margin = Inches(0.65)
        section.right_margin = Inches(0.65)

    style = document.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(10.5)

    name = document.add_paragraph()
    name.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = name.add_run(CONTACT["name"])
    set_run_font(run, size=18, bold=True, color=RGBColor(0x0C, 0x1D, 0x36))
    name.paragraph_format.space_after = Pt(2)

    contact = document.add_paragraph()
    contact.paragraph_format.space_after = Pt(2)
    r = contact.add_run(f'{CONTACT["location"]}  ·  {CONTACT["phone"]}  ·  ')
    set_run_font(r, size=10, color=RGBColor(0x33, 0x41, 0x55))
    add_hyperlink(contact, CONTACT["email"], f"mailto:{CONTACT['email']}")

    links = document.add_paragraph()
    links.paragraph_format.space_after = Pt(8)
    add_hyperlink(links, "Portfolio", CONTACT["portfolio"])
    r = links.add_run("  ·  ")
    set_run_font(r, size=10, color=RGBColor(0x33, 0x41, 0x55))
    add_hyperlink(links, "LinkedIn", CONTACT["linkedin"])
    r = links.add_run("  ·  ")
    set_run_font(r, size=10, color=RGBColor(0x33, 0x41, 0x55))
    add_hyperlink(links, CONTACT["github"][0][0], CONTACT["github"][0][1])
    r = links.add_run("  ·  ")
    set_run_font(r, size=10, color=RGBColor(0x33, 0x41, 0x55))
    add_hyperlink(links, CONTACT["github"][1][0], CONTACT["github"][1][1])

    def heading(text):
        p = document.add_paragraph()
        run = p.add_run(text)
        set_run_font(run, size=11, bold=True, color=RGBColor(0x0C, 0x1D, 0x36))
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        pPr = p._p.get_or_add_pPr()
        pBdr = OxmlElement("w:pBdr")
        bottom = OxmlElement("w:bottom")
        bottom.set(qn("w:val"), "single")
        bottom.set(qn("w:sz"), "6")
        bottom.set(qn("w:space"), "1")
        bottom.set(qn("w:color"), "0C1D36")
        pBdr.append(bottom)
        pPr.append(pBdr)

    heading("PROFESSIONAL SUMMARY")
    p = document.add_paragraph(SUMMARY)
    p.paragraph_format.space_after = Pt(6)
    for run in p.runs:
        set_run_font(run, size=10.5)

    heading("TECHNICAL SKILLS")
    for label, value in SKILLS:
        p = document.add_paragraph()
        r = p.add_run(f"{label}: ")
        set_run_font(r, size=10.5, bold=True)
        r = p.add_run(value)
        set_run_font(r, size=10.5)
        p.paragraph_format.space_after = Pt(2)

    heading("PROFESSIONAL EXPERIENCE")
    for job in EXPERIENCE:
        p = document.add_paragraph()
        r = p.add_run(
            f'{job["title"]}  |  {job["company"]}  |  {job["location"]}'
        )
        set_run_font(r, size=10.5, bold=True)
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(0)
        meta = document.add_paragraph(job["dates"])
        meta.paragraph_format.space_after = Pt(2)
        for run in meta.runs:
            set_run_font(run, size=10, color=RGBColor(0x33, 0x41, 0x55))
        for bullet in job["bullets"]:
            bp = document.add_paragraph(bullet, style="List Bullet")
            bp.paragraph_format.space_after = Pt(2)
            for run in bp.runs:
                set_run_font(run, size=10.5)

    heading("PROJECT EXPERIENCE")
    for project in PROJECTS:
        p = document.add_paragraph()
        if project.get("url"):
            add_hyperlink(p, project["name"], project["url"])
            r = p.add_run(f' - {project["subtitle"]}')
        else:
            r = p.add_run(f'{project["name"]} - {project["subtitle"]}')
        set_run_font(r, size=10.5, bold=True)
        p.paragraph_format.space_before = Pt(6)
        for bullet in project["bullets"]:
            bp = document.add_paragraph(bullet, style="List Bullet")
            bp.paragraph_format.space_after = Pt(2)
            for run in bp.runs:
                set_run_font(run, size=10.5)

    heading("EDUCATION")
    p = document.add_paragraph()
    r = p.add_run(EDUCATION["degree"])
    set_run_font(r, size=10.5, bold=True)
    r = p.add_run(
        f'  |  {EDUCATION["school"]}  |  {EDUCATION["location"]}'
    )
    set_run_font(r, size=10.5)

    document.save(DOCX_PATH)
    print(f"Wrote {DOCX_PATH}")


if __name__ == "__main__":
    build_pdf()
    build_docx()
