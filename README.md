<!-- SPDX-License-Identifier: MIT -->

# PITOp

PITOp (Physics-Informed Topology Optimization) is a PyTorch
framework under development for designing geometries in fluid
flows.

## Installation

PITOp requires Python 3.11 or 3.12. To get the source code, clone the repository
and enter its directory.

```sh
git clone https://github.com/jaisler/PITOp.git pitop
cd pitop
```

From the repository root, create and activate a virtual environment. These
commands are for macOS and Linux. Use `python3.11` if you have Python 3.11.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

The editable install adds the `pitop` command to the environment and picks up
changes to the Python source as you develop. For a regular installation, use
`python -m pip install .` in the last step.

To install PITOp with the 'test' extra, which includes pytest, use the command
below
```sh
python -m pip install ".[test]"
```

For an editable development install with the same test dependencies, use
`python -m pip install -e ".[test]"` in the installation step.

## Running PITOp

With the environment active, run the example from the repository root.

```sh
pitop --config configs/configuration.yaml
```
