#!/bin/python

#!/usr/bin/env python3

from pathlib import Path
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
)

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet


class PDFReport:

    def write(self, assets, output):

        Path(output).parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        output = str(output)

        doc = SimpleDocTemplate(output)

        styles = getSampleStyleSheet()

        elements = []

        elements.append(
            Paragraph(
                "Recon Assessment Report",
                styles["Heading1"],
            )
        )

        table_data = [
            [
                "Host",
                "Port",
                "Service",
            ]
        ]

        for asset in assets:

            table_data.append(
                [
                    asset.get("host"),
                    str(asset.get("port")),
                    asset.get("service"),
                ]
            )

        table = Table(
            table_data,
            colWidths=[
                2.5 * inch,
                1 * inch,
                2 * inch,
            ],
        )

        table.setStyle(
            TableStyle(
                [
                    ("GRID", (0, 0), (-1, -1), 1, colors.black),
                    ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
                    ("ALIGN", (1, 1), (-1, -1), "CENTER"),
                ]
            )
        )

        elements.append(table)

        doc.build(elements)
