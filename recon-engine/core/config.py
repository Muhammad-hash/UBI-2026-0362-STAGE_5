#!/bin/python3

from pathlib import Path
import yaml


class Config:
    def __init__(self, path="config/default.yaml"):
        self.path = Path(path)

        if not self.path.exists():
            raise FileNotFoundError(self.path)

        with open(self.path, "r") as f:
            self.data = yaml.safe_load(f)

    def get(self, key, default=None):
        return self.data.get(key, default)
