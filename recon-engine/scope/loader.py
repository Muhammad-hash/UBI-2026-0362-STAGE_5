#!/bin/python

import csv


class ScopeLoader:
    def __init__(self):
        self.allowed = []
        self.denied = []

    def load(self, csv_file):
        with open(csv_file, newline="") as f:
            reader = csv.DictReader(f)

            for row in reader:
                asset = row["asset"].strip()
                scope = row["scope"].strip().upper()

                if scope == "IN":
                    self.allowed.append(asset)
                else:
                    self.denied.append(asset)

        return self
