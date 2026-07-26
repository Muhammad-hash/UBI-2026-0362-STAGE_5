#!/bin/python

#!/usr/bin/env python3

import json


class DiagnosticsParser:

    def parse(self, text):

        data = json.loads(text)

        return {
            "support_user": data.get("support_user"),
            "support_password": data.get("support_password"),
            "signal_service": data.get("signal_service"),
            "status": data.get("status"),
            "note": data.get("note"),
        }
