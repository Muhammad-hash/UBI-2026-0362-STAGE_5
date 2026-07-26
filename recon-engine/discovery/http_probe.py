#!/bin/python3

#!/usr/bin/env python3

import requests
from bs4 import BeautifulSoup


class HTTPProbe:

    def __init__(self, timeout=3):
        self.timeout = timeout

    def probe(self, url):

        try:

            response = requests.get(
                url,
                timeout=self.timeout,
                allow_redirects=True,
            )

            title = ""

            try:
                soup = BeautifulSoup(response.text, "html.parser")

                if soup.title:
                    title = soup.title.text.strip()

            except Exception:
                pass

            return {

                "url": url,

                "status": response.status_code,

                "length": len(response.text),

                "title": title,

                "redirect": response.url != url,

                "headers": dict(response.headers),

            }

        except Exception as e:

            return {

                "url": url,

                "error": str(e),

            }
