import io
import os
import pandas as pd
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def generate_pdf_report(part1_res, part2_res, part3_res, insights_dict):
    """
    Generates a PDF document buffer containing the executive report for Jar management.
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=colors.HexColor('#6C2BD9'),
        spaceAfter=12
    )

    h2_style = ParagraphStyle(
        'DocH2',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=colors.HexColor('#0F172A'),
        spaceBefore=14,
        spaceAfter=6
    )

    body_style = ParagraphStyle(
        'DocBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor('#334155')
    )

    bold_body = ParagraphStyle(
        'DocBodyBold',
        parent=body_style,
        fontName='Helvetica-Bold'
    )

    elements = []

    # Title & Subtitle
    elements.append(Paragraph("Jar Sales & Growth Strategy Executive Report", title_style))
    elements.append(Paragraph("<b>Author:</b> Prod Expert & Growth Manager | <b>Platform:</b> Jar Financial Fitness Platform", body_style))
    elements.append(Spacer(1, 10))

    # Executive Overview
    elements.append(Paragraph("Executive Overview", h2_style))
    overview_text = (
        "This report provides end-to-end analytical findings across product category profitability, "
        "Furniture sales target achievement trends, and top state regional performance. "
        "Actionable growth directives are outlined for strategic alignment across Jar's platform."
    )
    elements.append(Paragraph(overview_text, body_style))
    elements.append(Spacer(1, 10))

    # PART 1: Sales & Profitability Table
    elements.append(Paragraph("Part 1: Sales & Profitability Analysis", h2_style))
    cat_df = part1_res['category_summary']
    
    # Build Table Data
    table_data = [["Category", "Total Sales (₹)", "Total Profit (₹)", "Orders", "Avg Profit/Order", "Profit Margin (%)"]]
    for _, row in cat_df.iterrows():
        table_data.append([
            str(row['Category']),
            f"₹{row['Total_Sales']:,.0f}",
            f"₹{row['Total_Profit']:,.0f}",
            f"{row['Unique_Orders']}",
            f"₹{row['Avg_Profit_Per_Order']:.2f}",
            f"{row['Profit_Margin_Pct']:.2f}%"
        ])
    
    t1 = Table(table_data, colWidths=[90, 95, 95, 60, 95, 95])
    t1.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#6C2BD9')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('ALIGN', (1,0), (-1,-1), 'RIGHT'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
    ]))
    elements.append(t1)
    elements.append(Spacer(1, 10))

    # Part 1 Insights
    for ins in insights_dict['part1']:
        elements.append(Paragraph(f"• <b>{ins['title']}:</b> {ins['detail']}", body_style))
        elements.append(Spacer(1, 4))

    elements.append(Spacer(1, 10))

    # PART 2: Target Achievement
    elements.append(Paragraph("Part 2: Furniture Target Achievement Analysis", h2_style))
    p2_sum = part2_res['summary']
    p2_text = (
        f"<b>Total Furniture Target:</b> ₹{p2_sum['Total_Target']:,.0f} | "
        f"<b>Total Actual Sales:</b> ₹{p2_sum['Total_Actual']:,.0f} | "
        f"<b>Overall Achievement Rate:</b> {p2_sum['Overall_Achievement_Pct']:.1f}%"
    )
    elements.append(Paragraph(p2_text, body_style))
    elements.append(Spacer(1, 6))

    for ins in insights_dict['part2']:
        elements.append(Paragraph(f"• <b>{ins['title']}:</b> {ins['detail']}", body_style))
        elements.append(Spacer(1, 4))

    elements.append(Spacer(1, 10))

    # PART 3: Regional Insights Table
    elements.append(Paragraph("Part 3: Regional Performance Insights (Top 5 States)", h2_style))
    st_df = part3_res['top_states']
    
    t3_data = [["State", "Order Count", "Total Sales (₹)", "Total Profit (₹)", "Avg Profit/Order", "Margin (%)"]]
    for _, row in st_df.iterrows():
        t3_data.append([
            str(row['State']),
            f"{row['Order_Count']}",
            f"₹{row['Total_Sales']:,.0f}",
            f"₹{row['Total_Profit']:,.0f}",
            f"₹{row['Avg_Profit_Per_Order']:.2f}",
            f"{row['Profit_Margin_Pct']:.2f}%"
        ])
        
    t3 = Table(t3_data, colWidths=[100, 75, 95, 95, 95, 70])
    t3.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#4F46E5')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('ALIGN', (1,0), (-1,-1), 'RIGHT'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
    ]))
    elements.append(t3)
    elements.append(Spacer(1, 10))

    for ins in insights_dict['part3']:
        elements.append(Paragraph(f"• <b>{ins['title']}:</b> {ins['detail']}", body_style))
        elements.append(Spacer(1, 4))

    # Build PDF
    doc.build(elements)
    buffer.seek(0)
    return buffer
