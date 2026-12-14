# SPDX-License-Identifier: MIT

import subprocess
import sysconfig
from pathlib import Path


def test_cli_runs_example_config(tmp_path):
    cli = Path(sysconfig.get_path("scripts")) / "pitop"
    config = Path(__file__).resolve().parents[1] / "configs" / "configuration.yaml"

    subprocess.run([cli, "--config", config], cwd=tmp_path, check=True)
