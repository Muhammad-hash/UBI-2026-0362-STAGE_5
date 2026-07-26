#!/bin/python3

#!/usr/bin/env python3


class WildcardDetector:

    def compare(self, baseline, candidate):
        """
        Returns:
            suppress -> looks like wildcard response
            retain   -> unique response
        """

        if baseline == candidate:
            return "suppress"

        return "retain"
