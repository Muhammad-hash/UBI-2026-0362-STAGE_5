#!/bin/python

#!/usr/bin/env python3

import re


class TechnologyDiscovery:

    def identify(self, asset):

        banner = asset.get("banner", "").lower()
        service = asset.get("service", "").lower()

        technology = "Unknown"
        version = ""
        category = "unknown"
        confidence = "low"

        if "nginx" in banner:
            technology = "nginx"
            category = "web-server"
            confidence = "high"

            match = re.search(r"nginx/?([0-9.]+)?", banner)

            if match and match.group(1):
                version = match.group(1)

        elif "apache" in banner:
            technology = "apache"
            category = "web-server"
            confidence = "high"

            match = re.search(r"apache/?([0-9.]+)?", banner)

            if match and match.group(1):
                version = match.group(1)

        elif "openssh" in banner:
            technology = "OpenSSH"
            category = "ssh"
            confidence = "high"

            match = re.search(r"openssh[_/ ]([0-9.]+)", banner)

            if match:
                version = match.group(1)

        elif service == "http":
            technology = "HTTP Service"
            category = "web"
            confidence = "medium"

        elif service == "https":
            technology = "HTTPS Service"
            category = "web"
            confidence = "medium"

        return {
            "technology": technology,
            "version": version,
            "category": category,
            "confidence": confidence,
        }
