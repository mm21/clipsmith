(cli)=
# CLI

## Forging clips

The command `clipsmith forge` is the entry point for creating new clips. Operations for concatenation, duration trimming, duration scaling, resolution scaling, and audio can be specified together in one command.

<!-- pyprojkit-example-start test="test/test_examples.py::test_forge_help" show="stdout" -->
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
<!-- pyprojkit-example-end -->

### Concatenating

Concatenate multiple clips into a single one:

```bash
# Combine specific files
clipsmith forge clip1.mp4 clip2.mp4 combined.mp4

# Combine all clips from a folder
clipsmith forge input_folder/ combined.mp4
```

For any folders passed as inputs, their contents are recursively scanned depth-first to aggregate input videos.

### Trimming

Trim clips using start and end time offsets:

```bash
# Trim to specific time range
clipsmith forge --trim-start 1.0 --trim-end 5.0 input.mp4 output.mp4

# Trim just the start
clipsmith forge --trim-start 1.0 input.mp4 output.mp4

# Trim just the end
clipsmith forge --trim-end 5.0 input.mp4 output.mp4
```

### Rescaling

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
## Clip playbooks
-->

## Input folder caching

For input folders with many videos, the process of scanning and validating input files can be time-consuming. In such cases, pass `--cache` to cache video metadata per folder. In case of multiple or interrupted invocations, ClipSmith will use this cache to quickly begin its work.
