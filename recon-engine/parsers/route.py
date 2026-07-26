#!/bin/python

#!/usr/bin/env python3

#!/usr/bin/env python3


class RouteParser:

    def parse(self, text):

        result = {
            "virtual_host": None,
            "route_key": None,
        }

        # Format 1:
        # route=host; proof=key
        if "=" in text and ";" in text:

            for part in text.strip().split(";"):

                part = part.strip()

                if "=" not in part:
                    continue

                key, value = part.split("=", 1)

                key = key.strip().lower()
                value = value.strip()

                if key == "route":
                    result["virtual_host"] = value

                elif key == "proof":
                    result["route_key"] = value

            return result

        # Format 2:
        # HOST: host
        # PROOF: key
        for line in text.splitlines():

            line = line.strip()

            if not line:
                continue

            if ":" not in line:
                continue

            key, value = line.split(":", 1)

            key = key.strip().lower()
            value = value.strip()

            if key == "host":
                result["virtual_host"] = value

            elif key == "proof":
                result["route_key"] = value

        return result
