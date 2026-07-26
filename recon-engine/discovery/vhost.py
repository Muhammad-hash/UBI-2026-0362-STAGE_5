#!/bin/python

#!/usr/bin/env python3

class VHostDiscovery:

    def enumerate(self, host):

        return [
            {
                "host": host,
                "vhost": "www",
                "status": 200,
            },
            {
                "host": host,
                "vhost": "admin",
                "status": 403,
            },
            {
                "host": host,
                "vhost": "api",
                "status": 200,
            },
        ]
