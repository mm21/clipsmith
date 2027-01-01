"""
Examples shown in documentation.
"""

import os
import shutil
import subprocess
from pathlib import Path

from pytest import fixture, mark

from clipsmith import Context

from .conftest import get_inputs


@fixture
def example_inputs(tmp_path: Path) -> list[Path]:
    """
    Get input videos of about 6 seconds each, long enough to be trimmed.
    """
    paths = [tmp_path / "input1.mp4", tmp_path / "input2.mp4"]

    context = Context()
    for path in paths:
        context.forge(path, get_inputs() * 2)
    context.doit()

    return paths


@mark.example
def test_forge_help():
    # example: off
    proc = subprocess.run(
        ["clipsmith", "forge", "--help"],
        # get the same output regardless of terminal, including in GitHub Actions in
        # which typer would otherwise use colors
        env=os.environ
        | {
            "COLUMNS": "100",
            "PYTHONIOENCODING": "utf-8",
            "_TYPER_FORCE_DISABLE_TERMINAL": "1",
        },
        capture_output=True,
        encoding="utf-8",
        check=True,
    )
    assert "Usage: clipsmith forge" in proc.stdout

    # leave out padding
    print("\n".join(line.rstrip() for line in proc.stdout.strip().splitlines()))


@mark.example
def test_context(example_inputs: list[Path]):
    # example: off
    for path in example_inputs:
        shutil.copy(path, path.name)
    # example: on
    from pathlib import Path

    from clipsmith import Context

    # Create a context
    context = Context()

    # Forge a new clip from input files
    clip = context.forge(Path("output.mp4"), [Path("input1.mp4"), Path("input2.mp4")])

    # Execute all pending operations
    context.doit()

    print(f"Forged {clip.path}: {clip.duration:.0f} seconds")
    # example: off
    assert clip.path.is_file()


@mark.example
def test_clips(example_inputs: list[Path]):
    # example: off
    for path in example_inputs:
        shutil.copy(path, path.name)
    # example: on
    from pathlib import Path

    from clipsmith import (
        Context,
        DurationParams,
        OperationParams,
        ResolutionParams,
    )

    context = Context()
    inputs = [Path("input1.mp4"), Path("input2.mp4")]

    # Trimming
    clip1 = context.forge(
        Path("output1.mp4"),
        inputs,
        OperationParams(
            duration_params=DurationParams(
                trim_start=1.0,  # Start at 1 second
                trim_end=5.0,  # End at 5 seconds
            ),
        ),
    )

    # Time scaling
    clip2 = context.forge(
        Path("output2.mp4"),
        inputs,
        OperationParams(
            duration_params=DurationParams(
                scale=0.5,  # Speed up by 2x
            ),
            audio=False,
        ),
    )

    # Resolution scaling
    clip3 = context.forge(
        Path("output3.mp4"),
        inputs,
        OperationParams(
            resolution_params=ResolutionParams(
                target=(480, 270),  # Scale to specific resolution
            ),
        ),
    )

    # Chain operations by reforging trimmed clip
    clip4 = clip1.reforge(
        Path("output4.mp4"),
        OperationParams(
            resolution_params=ResolutionParams(
                scale=0.5,  # Scale resolution by factor
            ),
        ),
    )

    # Execute all operations
    context.doit()

    for clip in (clip1, clip2, clip3, clip4):
        width, height = clip.resolution
        print(f"{clip.path}: {clip.duration:.0f} seconds, {width}x{height}")
    # example: off
    assert all(c.path.is_file() for c in (clip1, clip2, clip3, clip4))
