#!/bin/python

#!/usr/bin/env python3

class ServiceDiscovery:

    DEFAULT_SERVICES = {
        21: "ftp",
        22: "ssh",
        23: "telnet",
        25: "smtp",
        53: "dns",
        80: "http",
        110: "pop3",
        111: "rpcbind",
        135: "msrpc",
        139: "netbios",
        143: "imap",
        161: "snmp",
        389: "ldap",
        443: "https",
        445: "smb",
        465: "smtps",
        587: "submission",
        993: "imaps",
        995: "pop3s",
        1433: "mssql",
        1521: "oracle",
        2049: "nfs",
        2375: "docker",
        3306: "mysql",
        3389: "rdp",
        5000: "http-alt",
        5432: "postgresql",
        5900: "vnc",
        6379: "redis",
        8080: "http-proxy",
        8443: "https-alt",
        9200: "elasticsearch",
        11211: "memcached",
        27017: "mongodb"
    }

    def identify(self, port):

        return self.DEFAULT_SERVICES.get(
            port,
            "unknown"
        )
