"""Fixtures that load the SDK, both as committed and as the release pipeline regenerates it."""

from __future__ import annotations

import importlib
import os
import shutil
import subprocess
import sys
from collections.abc import Iterator
from pathlib import Path
from types import ModuleType

import pytest

PYTHON_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = PYTHON_DIR.parent
PACKAGE = "factorial_api_client"
# The real 2027-01-01 spec, trimmed to the api_public endpoints.
SPEC_PATH = Path(__file__).parent / "fixtures" / "openapi-2027-01-01.json"


@pytest.fixture(scope="session")
def regenerated_dir(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """Run release.py on a scratch copy of the repo, with the flags the beta workflow uses.

    The committed client targets an API version that documents no error
    responses, so only a client generated from a spec that does can show how
    they are handled.
    """
    root = tmp_path_factory.mktemp("repo")
    python_dir = root / "python"
    shutil.copytree(
        PYTHON_DIR,
        python_dir,
        ignore=shutil.ignore_patterns(".venv", "generated", "tests", "__pycache__", ".*_cache"),
    )
    shutil.copytree(REPO_ROOT / "scripts", root / "scripts")
    shutil.copytree(REPO_ROOT / "skills", root / "skills")

    result = subprocess.run(
        [
            sys.executable,
            "scripts/release.py",
            "--version=2027-01-01",
            f"--spec-path={SPEC_PATH}",
            "--set-version=4.0.0b0",
            "--no-publish",
        ],
        cwd=python_dir,
        env={**os.environ, "UV_PROJECT_ENVIRONMENT": sys.prefix, "UV_NO_SYNC": "1"},
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, f"release.py failed:\n{result.stdout}\n{result.stderr}"
    return python_dir


def _forget_package() -> None:
    for name in [m for m in sys.modules if m == PACKAGE or m.startswith(f"{PACKAGE}.")]:
        del sys.modules[name]


@pytest.fixture(scope="module", params=["committed", "regenerated"])
def sdk(request: pytest.FixtureRequest) -> Iterator[ModuleType]:
    """The factorial_api_client package, imported from the committed or the regenerated tree."""
    source = (
        PYTHON_DIR
        if request.param == "committed"
        else request.getfixturevalue("regenerated_dir")
    )
    _forget_package()
    sys.path.insert(0, str(source))
    try:
        package = importlib.import_module(PACKAGE)
        assert Path(str(package.__file__)).is_relative_to(source)
        yield package
    finally:
        sys.path.remove(str(source))
        _forget_package()
