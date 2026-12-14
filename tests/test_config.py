# SPDX-License-Identifier: MIT

import pytest

from pitop.io import load_config


def test_load_config_reads_yaml(tmp_path):
    config = tmp_path / "case.yaml"
    config.write_text("dimension: 2\nfiles:\n  geometry: case.geo\n", encoding="utf-8")

    assert load_config(config) == {"dimension": 2, "files": {"geometry": "case.geo"}}


def test_load_config_rejects_empty_file(tmp_path):
    config = tmp_path / "empty.yaml"
    config.touch()

    with pytest.raises(ValueError, match="Configuration file is empty"):
        load_config(config)
