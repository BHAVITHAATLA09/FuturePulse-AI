
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from xml.sax.saxutils import escape
from pathlib import Path


def report_generator_agent(
    market_report,
    data_report,
    demand_forecast,
    opportunities,
    validation_report
):

    output_folder = Path(__file__).resolve().parent.parent / "reports"
    output_folder.mkdir(exist_ok=True)

    file_path = output_folder / "FuturePulse_AI_Report.pdf"

    doc = SimpleDocTemplate(
        str(file_path),
        pagesize=A4,
        rightMargin=50,
        leftMargin=50,
        topMargin=50,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        textColor=colors.darkblue,
        alignment=TA_CENTER
    )

    story = []

    story.append(Paragraph("FUTUREPULSE AI", title_style))
    story.append(Paragraph(
        "AI Future Demand Predictor & Opportunity Creator",
        styles["Heading2"]
    ))
    story.append(Spacer(1, 20))

    sections = [
        ("1. Market Research", market_report),
        ("2. Data Analysis", data_report),
        ("3. Demand Prediction", demand_forecast),
        ("4. Business Opportunities", opportunities),
        ("5. Business Validation", validation_report)
    ]

    for heading, content in sections:
        story.append(Paragraph(heading, styles["Heading2"]))

        safe_content = escape(str(content)).replace("\n", "<br/>")

        story.append(
            Paragraph(safe_content, styles["BodyText"])
        )

        story.append(Spacer(1, 15))

    story.append(Spacer(1, 20))
    story.append(Paragraph(
        "Note: Predictions and recommendations are estimates "
        "and should be independently validated.",
        styles["Italic"]
    ))

    doc.build(story)

    print("\nReport generated successfully!")
    print("Saved at:", file_path)

    return str(file_path)


if __name__ == "__main__":

    report_generator_agent(
        "Sample market research findings",
        "Sample sales analysis",
        "Sample future demand forecast",
        "Sample business opportunities",
        "Sample business validation"
    )
