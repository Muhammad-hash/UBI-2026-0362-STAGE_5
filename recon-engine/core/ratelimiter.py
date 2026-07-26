#!/usr/bin/env python3

import threading
import time


class RateLimiter:

    def __init__(self, rate=25):
        self.delay = 1.0 / rate
        self.last = 0.0
        self.lock = threading.Lock()

    def wait(self):
        with self.lock:
            now = time.monotonic()
            elapsed = now - self.last

            if elapsed < self.delay:
                time.sleep(self.delay - elapsed)

            self.last = time.monotonic()
