(api)=
# API

## Context

The `Context` class provides the main interface for working with clips. It implements a task orchestration pattern using `doit`:

<!-- pyprojkit-example-start test="test/test_examples.py::test_context" show="code" -->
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
<!-- pyprojkit-example-end -->

Output, given inputs which are 6 seconds each:

<!-- pyprojkit-example-start test="test/test_examples.py::test_context" show="stdout" -->
```text
Forged output.mp4: 12 seconds
```
<!-- pyprojkit-example-end -->

## Clips

Clips can be manipulated using operation parameters for duration and resolution. A clip can be "reforged" into another clip, with `doit` managing orchestration of `ffmpeg` invocations.

<!-- pyprojkit-example-start test="test/test_examples.py::test_clips" show="code" -->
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
<!-- pyprojkit-example-end -->

Output, given the same inputs:

<!-- pyprojkit-example-start test="test/test_examples.py::test_clips" show="stdout" -->
```text
output1.mp4: 4 seconds, 960x540
output2.mp4: 6 seconds, 960x540
output3.mp4: 12 seconds, 480x270
output4.mp4: 4 seconds, 480x270
```
<!-- pyprojkit-example-end -->
