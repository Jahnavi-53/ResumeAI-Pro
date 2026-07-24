from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def create_report(name, email, phone, ats_score, match, skills):

    filename = "Resume_Report.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>ResumeAI Pro Report</b>", styles["Heading1"]))

    story.append(Paragraph(f"<b>Name:</b> {name}", styles["BodyText"]))
    story.append(Paragraph(f"<b>Email:</b> {email}", styles["BodyText"]))
    story.append(Paragraph(f"<b>Phone:</b> {phone}", styles["BodyText"]))

    story.append(Paragraph(f"<b>ATS Score:</b> {ats_score}/100", styles["BodyText"]))
    story.append(Paragraph(f"<b>Job Match:</b> {match}%", styles["BodyText"]))

    story.append(Paragraph("<b>Skills:</b>", styles["Heading2"]))

    for skill in skills:
        story.append(Paragraph(f"• {skill}", styles["BodyText"]))

    doc.build(story)

    return filename