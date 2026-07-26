#!/bin/python3

import argparse


def parse_args():
    parser = argparse.ArgumentParser(
        description="Recon Engine"
    )

    parser.add_argument(
        "--target",
        required=True,
    )

    parser.add_argument(
        "--scope",
        required=True,
    )

    parser.add_argument(
        "--output",
        default="run",
    )

    parser.add_argument(
        "--rate",
        type=int,
        default=25,
    )

    return parser.parse_args()
