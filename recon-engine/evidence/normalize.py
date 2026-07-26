#!/bin/python

##!/usr/bin/env python3

import json
import os


class Normalizer:

    def __init__(self):
        self.records = []
    
    def normalize(self, record, source_tool, source_file):

        return {
            "schema_version": "1.0",
            "observed_at": None,
            "target": record["host"],
            "host": record["host"],
            "port": record["port"],
            "protocol": record.get("transport", "tcp"),
            "service": record.get("service", "unknown"),
            "source_tool": source_tool,
            "source_file": source_file,
            "confidence": "high",
            "notes": "",
        }
    

    def add(self, asset):

        if hasattr(asset, "to_dict"):
            self.records.append(asset.to_dict())
        else:
            self.records.append(asset)

    def save(self, filename):

        os.makedirs(os.path.dirname(filename), exist_ok=True)

        with open(filename, "w") as f:
            json.dump(self.records, f, indent=4)
