import os
import subprocess
import sys
import textwrap
import tomllib
from pathlib import Path

import pytest


@pytest.mark.parametrize("filename", ["client-0.1.0", "client with spaces-0.1.0"])
def test_publish_command_tags_and_files(tmp_path, filename):
    root = Path(__file__).resolve().parents[1]
    workflow = (root / ".github/workflows/publish.yaml").read_text()
    command = textwrap.dedent(
        workflow.split(
            "      - name: Push distributions as OCI artifact\n        run: |\n", 1
        )[1]
    )
    project = (root / "pyproject.toml").read_text()
    (tmp_path / "pyproject.toml").write_text(project)
    version = tomllib.loads(project)["project"]["version"]
    dist = tmp_path / "dist"
    dist.mkdir()
    for extension in (".whl", ".tar.gz"):
        (dist / f"{filename}{extension}").touch()

    result = subprocess.run(
        [
            "bash",
            "-ec",
            'uv() { shift 2; "$PYTHON" "$@"; }\n'
            "oras() { printf '%s\\n' \"$@\"; }\n" + command,
        ],
        cwd=tmp_path,
        env={
            **os.environ,
            "GITHUB_REPOSITORY": "Ibexa/Agent-Platform-Python-API",
            "PYTHON": sys.executable,
        },
        capture_output=True,
        text=True,
        check=True,
    )

    assert result.stdout.splitlines() == [
        "push",
        f"ghcr.io/ibexa/agent-platform-python-api:{version},latest",
        "--artifact-type",
        "application/vnd.python.distribution",
        f"./{filename}.whl:application/zip",
        f"./{filename}.tar.gz:application/gzip",
    ]
