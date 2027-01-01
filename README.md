<!-- TODO: logo using glyphsynth -->

# ClipSmith

<!-- pyprojkit-description-start -->
Utility to work with video clips, especially suited for creating timelapses from dashcam footage
<!-- pyprojkit-description-end -->

<!-- pyprojkit-badges-start -->
[![Python versions](https://img.shields.io/pypi/pyversions/clipsmith.svg)](https://pypi.org/project/clipsmith)
[![PyPI](https://img.shields.io/pypi/v/clipsmith?color=%2334D058&label=pypi%20package)](https://pypi.org/project/clipsmith)
[![Coverage](./badges/cov.svg?dummy=8484744)]()
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![Preflight](https://github.com/mm21/clipsmith/actions/workflows/pyprojkit-preflight.yml/badge.svg?branch=main)](https://github.com/mm21/clipsmith/actions/workflows/pyprojkit-preflight.yml)
[![Release](https://github.com/mm21/clipsmith/actions/workflows/pyprojkit-release.yml/badge.svg)](https://github.com/mm21/clipsmith/actions/workflows/pyprojkit-release.yml)
[![Docs](https://github.com/mm21/clipsmith/actions/workflows/pyprojkit-docs.yml/badge.svg)](https://github.com/mm21/clipsmith/actions/workflows/pyprojkit-docs.yml) <!-- pyprojkit-badges-end -->

<!-- pyprojkit-documentation-start -->
View the full documentation here: <https://mm21.github.io/clipsmith/>
<!-- pyprojkit-documentation-end -->

<!-- pyprojkit-toc-start max=4 -->
- [Overview](#overview)
- [Getting started](#getting-started)
- [CLI](#cli)
  - [Forging clips](#forging-clips)
    - [Concatenating](#concatenating)
    - [Trimming](#trimming)
    - [Rescaling](#rescaling)
  - [Input folder caching](#input-folder-caching)
- [API](#api)
  - [Context](#context)
  - [Clips](#clips)
<!-- pyprojkit-toc-end -->

## Overview

<!-- pyprojkit-include-start file="doc/_overview.md" -->
This project leverages [FFmpeg](https://ffmpeg.org/) and [doit](https://pydoit.org/) to provide a user-friendly utility for working with video clips and orchestrating pipelines of video editing operations. Clips can be readily concatenated, trimmed, and/or rescaled in a single command. This is especially useful for working with dashcam footage wherein there are many short video files to manage.
<!-- pyprojkit-include-end -->

<!-- pyprojkit-include-start file="doc/guide/getting-started.md" level=2 -->
## Getting started

First, ensure you have ffmpeg installed:

```bash
# Ubuntu/Debian
sudo apt install ffmpeg

# macOS
brew install ffmpeg

# Windows
# Download from https://ffmpeg.org/download.html
```

Then install using pip:

```bash
pip install clipsmith
```
<!-- pyprojkit-include-end -->

<!-- pyprojkit-include-start file="doc/guide/cli.md" level=2 -->
## CLI

### Forging clips

The command `clipsmith forge` is the entry point for creating new clips. Operations for concatenation, duration trimming, duration scaling, resolution scaling, and audio can be specified together in one command.

```text
Usage: clipsmith forge [OPTIONS] {inputs}... {output}

 Create a video from one or more videos with specified operations applied

╭─ Arguments ──────────────────────────────────────────────────────────────────────────────────────╮
│ *    inputs      <path>  One or more paths to input video(s) or folder(s) of videos [required]   │
│ *    output      <path>  Path to output video [required]                                         │
╰──────────────────────────────────────────────────────────────────────────────────────────────────╯
╭─ Options ────────────────────────────────────────────────────────────────────────────────────────╮
│ --trim-start                    <float>                         Start offset (seconds) in input  │
│                                                                 file(s)                          │
│ --trim-end                      <float>                         End offset (seconds) in input    │
│                                                                 file(s)                          │
│ --dur-scale                     <float>                         Scale duration by scale factor   │
│ --dur-target                    <float>                         Scale duration to target         │
│                                                                 (seconds)                        │
│ --res-scale                     <float>                         Scale resolution by scale factor │
│ --res-target                    <str>                           Scale resolution to target as    │
│                                                                 WIDTH:HEIGHT                     │
│ --audio         --no-audio                                      Whether to pass through audio to │
│                                                                 output (not yet supported with   │
│                                                                 time scaling)                    │
│                                                                 [default: audio]                 │
│ --recurse       --no-recurse                                    Whether to recurse into input    │
│                                                                 folder(s)                        │
│                                                                 [default: no-recurse]            │
│ --cache         --no-cache                                      Whether to store a cache of      │
│                                                                 video metadata in input          │
│                                                                 folder(s)                        │
│                                                                 [default: no-cache]              │
│ --log-level                     <quiet|panic|fatal|error|warni  Log level passed to ffmpeg       │
│                                 ng|info|verbose|debug|trace>    [default: info]                  │
│ --help                                                          Show this message and exit.      │
╰──────────────────────────────────────────────────────────────────────────────────────────────────╯
```

#### Concatenating

Concatenate multiple clips into a single one:

```bash
# Combine specific files
clipsmith forge clip1.mp4 clip2.mp4 combined.mp4

# Combine all clips from a folder
clipsmith forge input_folder/ combined.mp4
```

For any folders passed as inputs, their contents are recursively scanned depth-first to aggregate input videos.

#### Trimming

Trim clips using start and end time offsets:

```bash
# Trim to specific time range
clipsmith forge --trim-start 1.0 --trim-end 5.0 input.mp4 output.mp4

# Trim just the start
clipsmith forge --trim-start 1.0 input.mp4 output.mp4

# Trim just the end
clipsmith forge --trim-end 5.0 input.mp4 output.mp4
```

#### Rescaling

Rescale video duration and resolution:

```bash
# Speed up by factor (e.g. 2x faster)
clipsmith forge --dur-scale 0.5 --no-audio input.mp4 output.mp4

# Slow down by factor (e.g. 2x slower)
clipsmith forge --dur-scale 2.0 --no-audio input.mp4 output.mp4

# Rescale duration to specific value in seconds
clipsmith forge --dur-target 60.0 --no-audio input.mp4 output.mp4

# Rescale resolution by factor
clipsmith forge --res-scale 0.5 input.mp4 output.mp4

# Rescale resolution to specific value as WIDTH:HEIGHT
clipsmith forge --res-target 480:270 input.mp4 output.mp4
```

<!-- TODO:
### Clip playbooks
-->

### Input folder caching

For input folders with many videos, the process of scanning and validating input files can be time-consuming. In such cases, pass `--cache` to cache video metadata per folder. In case of multiple or interrupted invocations, ClipSmith will use this cache to quickly begin its work.
<!-- pyprojkit-include-end -->

<!-- pyprojkit-include-start file="doc/guide/api.md" level=2 -->
## API

### Context

The `Context` class provides the main interface for working with clips. It implements a task orchestration pattern using `doit`:

```python
from pathlib import Path

from clipsmith import Context

# Create a context
context = Context()

# Forge a new clip from input files
clip = context.forge(Path("output.mp4"), [Path("input1.mp4"), Path("input2.mp4")])

# Execute all pending operations
context.doit()

print(f"Forged {clip.path}: {clip.duration:.0f} seconds")
```

Output, given inputs which are 6 seconds each:

```text
Forged output.mp4: 12 seconds
```

### Clips

Clips can be manipulated using operation parameters for duration and resolution. A clip can be "reforged" into another clip, with `doit` managing orchestration of `ffmpeg` invocations.

```python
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
```

Output, given the same inputs:

```text
output1.mp4: 4 seconds, 960x540
output2.mp4: 6 seconds, 960x540
output3.mp4: 12 seconds, 480x270
output4.mp4: 4 seconds, 480x270
```
<!-- pyprojkit-include-end -->
