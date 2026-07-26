#!/bin/python3

from recon.cli.arguments import parse_args
from recon.core.engine import ReconEngine


def main():

    args = parse_args()

    engine = ReconEngine(
        scope_file=args.scope,
        rate=args.rate,
    )

    engine.run()


if __name__ == "__main__":
    main()
