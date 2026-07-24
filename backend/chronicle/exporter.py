import io
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def generate_incident_pdf_bytes(incident_data: dict) -> bytes:
    """Generates a PDF document for an incident report and returns raw PDF bytes."""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
    story = []
    styles = getSampleStyleSheet()

    # Title style
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=22,
        leading=26,
        textColor=colors.HexColor("#C8A97E"),
        spaceAfter=12
    )

    h2_style = ParagraphStyle(
        'DocH2',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=colors.HexColor("#121217"),
        spaceBefore=12,
        spaceAfter=6
    )

    body_style = ParagraphStyle(
        'DocBody',
        parent=styles['BodyText'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#1E1E28")
    )

    # Document Header
    story.append(Paragraph("CASTELLAN — INCIDENT AUDIT REPORT", title_style))
    story.append(Spacer(1, 10))

    # Summary Metadata Table
    summary_table_data = [
        ["Incident ID:", incident_data.get("incident_id", "N/A"), "Session ID:", incident_data.get("session_id", "N/A")],
        ["Agent Name:", incident_data.get("agent", {}).get("name", "N/A"), "Agent Type:", incident_data.get("agent", {}).get("type", "N/A")],
        ["Intervention:", incident_data.get("action_taken", "N/A").upper(), "Severity:", incident_data.get("anomaly", {}).get("severity", "N/A")],
        ["Trust Score:", f"{incident_data.get('trust_before', 1.0):.2f} -> {incident_data.get('trust_after', 1.0):.2f}", "Prevented Damage:", f"${incident_data.get('prevented_cost', 0.0):.2f}"],
        ["Created At:", incident_data.get("created_at", "N/A"), "Resolution Time:", f"{incident_data.get('resolution_ms', 120.0):.1f} ms"]
    ]

    summary_table = Table(summary_table_data, colWidths=[110, 160, 110, 160])
    summary_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#F8F9FA")),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor("#121217")),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (2, 0), (2, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#E2E8F0")),
    ]))

    story.append(summary_table)
    story.append(Spacer(1, 15))

    # Root Cause Explanation Section
    story.append(Paragraph("Root Cause Analysis & Governance Summary", h2_style))
    story.append(Paragraph(incident_data.get("explanation", "No explanation available."), body_style))
    story.append(Spacer(1, 15))

    # Timeline Section
    story.append(Paragraph("Chronological Decision Timeline", h2_style))
    timeline_rows = [["Step", "Details"]]
    for item in incident_data.get("timeline", []):
        step_name = str(item.get("step", "event")).replace("_", " ").title()
        details = ", ".join(f"{k}={v}" for k, v in item.items() if k != "step")
        timeline_rows.append([step_name, details])

    timeline_table = Table(timeline_rows, colWidths=[180, 360])
    timeline_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#C8A97E")),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
    ]))

    story.append(timeline_table)
    
    # Build Document
    doc.build(story)
    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes
