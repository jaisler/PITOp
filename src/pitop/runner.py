# SPDX-License-Identifier: MIT
"""Coordinate framework."""

from pitop.io import load_config


def run(config_path) -> None:
    """Execute the configured PITOp optimization workflow.

    Returns
    -------
    None
        Results are written to the configured output directory.
    """

    # Configuration file
    params = load_config(config_path)


