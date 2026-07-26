#!/bin/python

#!/usr/bin/env python3

from collections import deque


class Scheduler:

    def __init__(self):

        self.queue = deque()

    def add(self, task):

        self.queue.append(task)

    def next(self):

        if self.queue:
            return self.queue.popleft()

        return None

    def empty(self):

        return len(self.queue) == 0

    def size(self):

        return len(self.queue)
