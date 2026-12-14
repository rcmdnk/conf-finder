from __future__ import annotations

import re
import sys
from pathlib import Path

from conf_finder import __version__

if sys.version_info >= (3, 11):
    import tomllib
else:
    import tomli as tomllib  # ty: ignore[import-not-found]


def test_version() -> None:
    # Check if version in pyproject.toml matches the version in __version__
    with (Path(__file__).parents[1] / 'pyproject.toml').open('rb') as f:
        version = tomllib.load(f)['project']['version']
    assert version == __version__


def test_version_format() -> None:
    # Version should follow semantic versioning (MAJOR.MINOR.PATCH)
    assert re.match(r'^\d+\.\d+\.\d+$', __version__)
