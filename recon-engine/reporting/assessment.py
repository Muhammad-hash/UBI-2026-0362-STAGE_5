#!/bin/python

#!/usr/bin/env python3

import json
from pathlib import Path
from datetime import datetime, timezone


class AssessmentReport:

    def __init__(self):

        self.started_at = datetime.now(
            timezone.utc
        ).isoformat()

    def write(
        self,
        outfile,
        assessment_id,
        target,
        assets,
        requests_used,
        remaining_budget,
        reports,
        evidence,
        status="completed",
        schema_version="1.0",
    ):

        outfile = Path(outfile)

        outfile.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        finished = datetime.now(
            timezone.utc
        ).isoformat()

        data = {

            "assessment_id": assessment_id,

            "schema_version": schema_version,

            "status": status,

            "started_at": self.started_at,

            "finished_at": finished,

            "target": target,

            "summary": {

                "assets_discovered": len(assets),

                "requests_used": requests_used,

                "remaining_budget": remaining_budget,

            },

            "reports": reports,

            "evidence": evidence,

        }

        with outfile.open(
            "w",
            encoding="utf-8",
        ) as f:

            json.dump(
                data,
                f,
                indent=4,
            )
