#!/bin/python

#!/usr/bin/env python3


class RobotsParser:

    def parse(self, text):

        paths = []

        for line in text.splitlines():

            line = line.strip()

            if not line:
                continue

            if line.lower().startswith("disallow:"):

                path = line.split(":", 1)[1].strip()

                if path:

                    paths.append(path)

        return paths
