#!/bin/python

#!/usr/bin/env python3

from pathlib import Path


class HTMLReport:

    def write(self, assets, output):

        Path(output).parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        html = [
            "<html>",
            "<head><title>Recon Report</title></head>",
            "<body>",
            "<h1>Recon Assessment Report</h1>",
            "<table border='1'>",
            "<tr><th>Host</th><th>Port</th><th>Service</th></tr>",
        ]

        for asset in assets:

            html.append(
                f"<tr>"
                f"<td>{asset.get('host')}</td>"
                f"<td>{asset.get('port')}</td>"
                f"<td>{asset.get('service')}</td>"
                f"</tr>"
            )

        html.extend([
            "</table>",
            "</body>",
            "</html>",
        ])

        with open(output, "w") as f:

            f.write("\n".join(html))
