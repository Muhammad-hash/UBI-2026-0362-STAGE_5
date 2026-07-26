#!/bin/python

#!/usr/bin/env python3


class JSONParser:

    def parse(self, data):

        return {

            "host": data.get("host"),

            "ip": data.get("ip"),

            "port": data.get("port"),

            "transport": data.get("protocol"),

        }
