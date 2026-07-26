#!/bin/python

#!/usr/bin/env python3

from recon.scope.loader import ScopeLoader


class ScopeValidator:

    def __init__(self, loader=None):

        self.allowed_assets = []
        self.denied_assets = []

        if loader is not None:
            self.allowed_assets = loader.allowed
            self.denied_assets = loader.denied

    def load(self, csv_file):

        loader = ScopeLoader().load(csv_file)

        self.allowed_assets = loader.allowed
        self.denied_assets = loader.denied

    def allowed(self, host, port):

        asset = f"{host}:{port}"

        return asset in self.allowed_assets

    def allowed_ports(self, host):

        ports = []

        for asset in self.allowed_assets:
            h, p = asset.split(":")
            if h == host:
                ports.append(int(p))

        return ports
