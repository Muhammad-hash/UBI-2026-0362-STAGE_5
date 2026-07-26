#!/bin/python

#!/usr/bin/env python3

from recon.parsers.xml_parser import XMLParser
from recon.parsers.json_parser import JSONParser
from recon.parsers.line_parser import LineParser


class ParserRegistry:

    def __init__(self):

        self.parsers = {
            "xml": XMLParser(),
            "json": JSONParser(),
            "line": LineParser(),
        }

    def parse(self, parser_type, data):

        if parser_type not in self.parsers:

            raise ValueError(
                f"Unknown parser: {parser_type}"
            )

        return self.parsers[parser_type].parse(data)
