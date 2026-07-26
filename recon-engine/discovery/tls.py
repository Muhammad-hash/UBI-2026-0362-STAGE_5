#!/bin/pyhon

#!/usr/bin/env python3

class TLSDiscovery:

    def inspect(self, host, port):

        if port == 443:

            return {
                "enabled": True,
                "version": "TLS 1.3",
                "cipher": "TLS_AES_256_GCM_SHA384",
            }

        return {
            "enabled": False,
            "version": None,
            "cipher": None,
        }
