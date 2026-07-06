"""
report.py

Generates PDF report.
"""

from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer
)

from reportlab.lib import colors

from reportlab.lib.styles import getSampleStyleSheet

from src.config import PDF_OUTPUT


class PDFReportGenerator:

    def generate(self, ranked_results):

        doc = SimpleDocTemplate(str(PDF_OUTPUT))

        styles = getSampleStyleSheet()

        elements = []

        elements.append(
            Paragraph(
                "Resume Screening Report",
                styles["Title"]
            )
        )

        elements.append(Spacer(1, 20))

        table_data = [[

            "Rank",

            "Candidate",

            "Score",

            "Matched Skills",

            "Missing Skills"

        ]]

        for r in ranked_results:

            table_data.append([

                r["Rank"],

                r["Name"],

                f'{r["Score"]}%',

                r.get("Matched Skills", ""),

                r.get("Missing Skills", "")

            ])

        table = Table(table_data)

        table.setStyle(

            TableStyle([

                ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),

                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

                ("GRID", (0, 0), (-1, -1), 1, colors.grey),

                ("BACKGROUND", (0, 1), (-1, -1), colors.beige),

                ("ALIGN", (0, 0), (-1, -1), "CENTER"),

                ("BOTTOMPADDING", (0, 0), (-1, 0), 10)

            ])

        )

        elements.append(table)

        doc.build(elements)

        return str(PDF_OUTPUT)