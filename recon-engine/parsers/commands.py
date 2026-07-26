#!/bin/python

#!/usr/bin/env python3

import re


class CommandParser:

    def parse(self, text):

        commands = []

        version = None

        authentication = None

        for line in text.splitlines():

            line = line.strip()

            if not line:
                continue

            if "version" in line.lower():

                m = re.search(
                    r"([0-9]+(?:\.[0-9]+)*)",
                    line,
                )

                if m:
                    version = m.group(1)

            if "auth" in line.lower():

                authentication = line

            matches = re.findall(
                r"[A-Z]{3,}",
                line,
            )

            for cmd in matches:

                if cmd not in commands:

                    commands.append(cmd)

        return {

            "commands": commands,

            "version": version,

            "authentication": authentication,

        }
