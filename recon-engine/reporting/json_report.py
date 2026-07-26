#!/bin/python

#!/usr/bin/env python3

import json
from pathlib import Path


class JSONReport:

    def write(self, assets, output):

        Path(output).parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        with open(output, "w") as f:

            json.dump(
                assets,
                f,
                indent=4,
            )
