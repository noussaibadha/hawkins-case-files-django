from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas



def build_casefile_pdf(casefile):
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    y = height - 50
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, f"Case File: {casefile.code}")
    y -= 25

    c.setFont("Helvetica", 12)
    c.drawString(50, y, f"Title: {casefile.title}")
    y -= 18
    c.drawString(50, y, f"Status: {casefile.status} | Threat: {casefile.threat_level} | Season: {casefile.season_ref}")
    y -= 18
    c.drawString(50, y, f"Date: {casefile.occurred_at} | Location: {casefile.location_main}")
    y -= 28

    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Summary")
    y -= 16
    c.setFont("Helvetica", 11)

    # simple wrap
    summary = casefile.summary or ""
    line = ""
    for word in summary.split():
        if len(line) + len(word) + 1 > 95:
            c.drawString(50, y, line)
            y -= 14
            line = word
        else:
            line = (line + " " + word).strip()
    if line:
        c.drawString(50, y, line)
        y -= 22

    # Tags
    tags = ", ".join([t.name for t in casefile.tags.all()]) or "-"
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Tags")
    y -= 16
    c.setFont("Helvetica", 11)
    c.drawString(50, y, tags)
    y -= 22

    # Evidence (top 5)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Evidence (top 5)")
    y -= 16
    c.setFont("Helvetica", 11)
    evidences = list(casefile.evidences.all()[:5])
    if not evidences:
        c.drawString(50, y, "-")
        y -= 14
    else:
        for ev in evidences:
            c.drawString(50, y, f"- [{ev.evidence_type}] {ev.label}")
            y -= 14

    y -= 10
    # Witness (top 3)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Witness reports (top 3)")
    y -= 16
    c.setFont("Helvetica", 11)
    reports = list(casefile.witness_reports.all()[:3])
    if not reports:
        c.drawString(50, y, "-")
        y -= 14
    else:
        for r in reports:
            c.drawString(50, y, f"- {r.witness_name} (credibility {r.credibility_score}/100)")
            y -= 14

    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer.getvalue()
