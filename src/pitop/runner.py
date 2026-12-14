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

    # Plan:
    # 1. Read geometry, mesh, flow.
    # 2. Sampling class
    # 3. Architecture class: MLP for now
    # 3. Surrogate model class
        # 3.a. NN model
        # 3.b. PINN residual
        # 3.c. Return surrogate model to be used in the optimization class
    # 4. Optimization class
