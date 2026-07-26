#!/bin/python

#!/usr/bin/env python3

import http.client


class WebDiscovery:
    def __init__(self, limiter):
        self.limiter = limiter
    def get(
        self,
        host,
        port,
        path="/",
        headers=None,
        username=None,
        password=None,
    ):

        import base64

        if headers is None:
           headers = {}

        if username is not None and password is not None:

            token = f"{username}:{password}"

            token = base64.b64encode(
                token.encode()
            ).decode()

            headers["Authorization"] = f"Basic {token}"
            
        self.limiter.wait()

        conn = http.client.HTTPConnection(
            host,
            port,
            timeout=5,
        )

        conn.request(
            "GET",
            path,
            headers=headers,
        )

        response = conn.getresponse()

        body = response.read().decode(
            errors="ignore"
        )

        result = {
            "status": response.status,
            "reason": response.reason,
            "headers": dict(response.getheaders()),
            "body": body,
        }

        conn.close()

        return result
    
    
    def robots(self, host, port, virtual_host):

        return self.get(
            host=host,
            port=port,
            path="/robots.txt",
            headers={
                "Host": virtual_host,
            },
        )
