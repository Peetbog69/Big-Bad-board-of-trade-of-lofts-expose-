import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)

def build_pdf():
    pdf_path = "/root/projects/board-of-trade-dossier/06-creative-otherworld-exhibit/BOARD_OF_TRADE_OTHERWORLD_DESIGN_SPEC.pdf"
    
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )
    
    styles = getSampleStyleSheet()
    
    # Custom palette: Dark atmospheric survival-horror tones
    c_primary = colors.HexColor("#8A1C14")     # Oxblood red
    c_secondary = colors.HexColor("#2C221E")   # Rust dark brown
    c_accent = colors.HexColor("#D49B24")      # Cadmium yellow / amber
    c_text = colors.HexColor("#1A1A1A")        # Dark charcoal
    c_muted = colors.HexColor("#555555")       # Muted gray
    c_bg_light = colors.HexColor("#F8F5F0")    # Aged paper parchment
    
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=c_primary,
        spaceAfter=3
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=13,
        textColor=c_accent,
        spaceAfter=8
    )
    
    meta_style = ParagraphStyle(
        'MetaText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=11,
        textColor=c_muted,
        spaceAfter=10
    )
    
    h1_style = ParagraphStyle(
        'SectionH1',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=11.5,
        leading=14,
        textColor=c_secondary,
        spaceBefore=10,
        spaceAfter=4
    )
    
    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=c_text,
        spaceAfter=5
    )
    
    bullet_style = ParagraphStyle(
        'BulletDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=11,
        textColor=c_text,
        leftIndent=10,
        spaceAfter=2.5
    )

    story = []
    
    # Title & Metadata
    story.append(Paragraph("BOARD OF TRADE: LEVEL 127", title_style))
    story.append(Paragraph("Liminal Horror Master Specification &bull; Silent Hill 3 &times; The Stanley Parable &times; P.T. &times; Quake I", subtitle_style))
    story.append(Paragraph("<b>Concept:</b> Tyler Gray &bull; <b>Narrator:</b> Robert &bull; <b>Art &amp; Technical Architecture:</b> Nimbo &amp; Milton Waddams", meta_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=c_primary, spaceBefore=2, spaceAfter=8))
    
    # Section 1: High Concept
    story.append(Paragraph("1. EXECUTIVE SUMMARY &amp; HIGH CONCEPT", h1_style))
    story.append(Paragraph(
        "<b>'Board of Trade: Level 127'</b> fuses the psychological terror of <i>Silent Hill 3</i> (Hatakeda dynamic wall peeling), the fourth-wall-breaking narrative comedy of <i>The Stanley Parable</i> (voiced by Robert), the oppressive industrial dread of <i>Quake I E1M3 (Trent Reznor)</i>, the panic of <i>Amnesia (the unseen water monster)</i>, and the recursive hallway loop of <i>P.T.</i>—all built around Tyler's real documented municipal health citations, 311 calls, and ignored mold maintenance receipts.",
        body_style
    ))
    
    # Section 2: Robert Narrator Engine
    story.append(Paragraph("2. THE NARRATOR ENGINE: ROBERT'S DESCENT", h1_style))
    story.append(Paragraph("<b>&bull; Loop 0 (The Compliant Tenant):</b> <i>'When Tyler stepped out onto the tenth floor, he immediately admired the historic craftsmanship. He walked calmly toward Apartment 127, taking care not to look too closely at the wallpaper, because Tyler was a good tenant who paid his administrative fees on time.'</i>", bullet_style))
    story.append(Paragraph("<b>&bull; Disobeying (Inspecting the Mold Bloom):</b> <i>'Tyler stopped. 'No, Tyler,' the Narrator said patiently. 'That is not black mold. That is merely an artisanal organic patina deliberately curated by our leasing team. Please proceed to the rent portal.''</i>", bullet_style))
    story.append(Paragraph("<b>&bull; Total Sanity Collapse (Otherworld Shift):</b> <i>'Tyler, stop clicking the 311 citation. The ceiling is NOT collapsing. The groaning is simply the building breathing... DO NOT LOOK BEHIND THE WATER HEATER.'</i>", bullet_style))

    # Section 3: Engine Matrix
    story.append(Paragraph("3. ENGINE ARCHITECTURE &amp; SCOPING MATRIX", h1_style))
    table_data = [
        [
            Paragraph("<b>Dimension</b>", body_style),
            Paragraph("<b>WebGL / Web Canvas (Flash-Era CRT)</b>", body_style),
            Paragraph("<b>Source SDK (Hammer / HL2)</b>", body_style),
            Paragraph("<b>Unreal Engine 5 (Nanite / Lumen)</b>", body_style)
        ],
        [
            Paragraph("<b>Aesthetic &amp; Roots</b>", bullet_style),
            Paragraph("Cursed early-2000s Flash / ARG web artifact", bullet_style),
            Paragraph("Grungy 2004 urban realism (<i>Stanley Parable</i> origin)", bullet_style),
            Paragraph("Cinematic photorealistic dread (<i>P.T.</i> clone)", bullet_style)
        ],
        [
            Paragraph("<b>Access &amp; Distribution</b>", bullet_style),
            Paragraph("<b>Zero-install instant browser play</b>", bullet_style),
            Paragraph("Custom Steam / Source SDK mod map", bullet_style),
            Paragraph("Heavy PC standalone download", bullet_style)
        ],
        [
            Paragraph("<b>Phase Role</b>", bullet_style),
            Paragraph("<b>PHASE 1: Core Public Web Exhibit</b>", bullet_style),
            Paragraph("<b>PHASE 2: Cult Standalone Mod Map</b>", bullet_style),
            Paragraph("<b>PHASE 3: High-End Cinematic Demo</b>", bullet_style)
        ]
    ]
    
    t = Table(table_data, colWidths=[1.1*inch, 2.2*inch, 2.1*inch, 2.0*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_bg_light),
        ('TEXTCOLOR', (0,0), (-1,0), c_primary),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#D8D0C5")),
        ('BOX', (0,0), (-1,-1), 1, c_secondary),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t)
    story.append(Spacer(1, 6))
    
    # Section 4: Recursive Loop Sequence
    story.append(Paragraph("4. RECURSIVE LOOP SEQUENCE (P.T. &times; STANLEY PARABLE)", h1_style))
    loop_data = [
        [Paragraph("<b>Loop</b>", body_style), Paragraph("<b>Environmental State</b>", body_style), Paragraph("<b>Robert's Narration &amp; Receipts</b>", body_style)],
        [Paragraph("<b>Loop 0</b>", bullet_style), Paragraph("Sterile corporate luxury loft marketing, bright lighting", bullet_style), Paragraph("Robert praises the property's historic prestige", bullet_style)],
        [Paragraph("<b>Loop 1</b>", bullet_style), Paragraph("Flickering 60Hz ballast, subtle water stain on ceiling", bullet_style), Paragraph("Robert dismisses the drip as an artisanal water feature", bullet_style)],
        [Paragraph("<b>Loop 2</b>", bullet_style), Paragraph("Wet carpet squelches, pipe groan sounds (Quake E1M3)", bullet_style), Paragraph("Ticket #4829 marked COMPLETED with 0-minute labor", bullet_style)],
        [Paragraph("<b>Loop 3</b>", bullet_style), Paragraph("Black mold blooms crawling across baseboards, door rattles", bullet_style), Paragraph("Water heater blowout report from 3 floors up", bullet_style)],
        [Paragraph("<b>Loop 4</b>", bullet_style), Paragraph("Amnesia-style splashing footsteps behind locked Unit 504", bullet_style), Paragraph("Kansas City Health Dept 311 citation nailed to door", bullet_style)],
        [Paragraph("<b>Loop 5</b>", bullet_style), Paragraph("Full Silent Hill Otherworld: oxidized rust, chain-link void", bullet_style), Paragraph("Robert's voice drops into demonic pitch; full evidence archive", bullet_style)]
    ]
    lt = Table(loop_data, colWidths=[0.8*inch, 3.3*inch, 3.3*inch])
    lt.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_bg_light),
        ('TEXTCOLOR', (0,0), (-1,0), c_primary),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#D8D0C5")),
        ('BOX', (0,0), (-1,-1), 1, c_secondary),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(lt)
    story.append(Spacer(1, 6))
    
    # Section 5: Actionable Next Steps
    story.append(Paragraph("5. ACTIONABLE EXECUTION ROADMAP", h1_style))
    story.append(Paragraph("1. <b>WebGL Phase 1 Prototype:</b> Build single-file 4:3 CRT experience with Robert TTS voice lines and Hatakeda peeling canvas.", bullet_style))
    story.append(Paragraph("2. <b>Source SDK 2013 Track:</b> Build Hammer `.vmf` map of Board of Trade hallway (the literal birthplace of <i>The Stanley Parable</i>!).", bullet_style))
    story.append(Paragraph("3. <b>GitHub Versioning:</b> All assets synced cleanly to `Peetbog69/Big-Bad-board-of-trade-of-lofts-expose-`.", bullet_style))
    
    doc.build(story)
    print("PDF build complete:", pdf_path)

if __name__ == "__main__":
    build_pdf()
