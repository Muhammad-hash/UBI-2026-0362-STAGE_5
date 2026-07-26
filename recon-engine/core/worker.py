#!/bin/python

#!/bin/python

from concurrent.futures import ThreadPoolExecutor, as_completed


class WorkerPool:

    def __init__(self, workers=4):
        self.workers = workers

    def run(self, fn, items):

        results = []

        with ThreadPoolExecutor(max_workers=self.workers) as executor:

            futures = [
                executor.submit(fn, item)
                for item in items
            ]

            for future in as_completed(futures):
                results.append(
                    future.result()
                )

        return results
