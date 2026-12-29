---
type: entity
title: audio-separator
status: developing
created: 2026-12-29
updated: 2026-12-29
tags:
  - linux
  - python
  - audio
  - cuda
  - tool
sources:
  - "[[UVR session]]"
---

# audio-separator

A command-line tool that splits a song into parts, such as vocals and instruments. It uses the same models as Ultimate Vocal Remover (UVR), without UVR's window. It is made by Andrew Beveridge: [python-audio-separator](https://github.com/nomadkaraoke/python-audio-separator).

> [!success] Status
> It works. Two models were tested on 2026-12-29 with an 8-second generated sound, so nothing is known yet about the quality on real music.

## Using it

```bash
export AUDIO_SEPARATOR_MODEL_DIR=~/.cache/audio-separator   # see below
mkdir -p $AUDIO_SEPARATOR_MODEL_DIR                         # it must exist

audio-separator song.flac                                   # the default model, a good start
audio-separator song.flac -m UVR-MDX-NET-Inst_HQ_3.onnx     # a certain model
audio-separator song.flac --single_stem Vocals              # only the vocals
audio-separator -l --list_filter=vocals --list_limit=5      # the best models for vocals
```

It writes one file per part to the current folder, or to `--output_dir`. A model is downloaded the first time you use it.

**Set the model folder.** By default, models go to `/tmp/audio-separator-models`. On this machine `/tmp` is in memory, so they would take up RAM and be gone after a restart. The default model alone is 640 MB.

## Package versions, and why it can be slow

Two packages do the calculating, and each must match a version of CUDA, NVIDIA's software for calculating on the graphics card:

| Model file | Runs on |
|---|---|
| `.ckpt`, such as the default model | torch |
| `.onnx` | ONNX Runtime |

torch brings its own CUDA libraries, and ONNX Runtime uses them too. **Both must be built for the same main version of CUDA.** The project's lock file, which `poetry install` follows, breaks this rule at version 0.49.1: torch 2.13 is for CUDA 13, and ONNX Runtime 1.23 is for CUDA 12.

The tool doesn't stop when this happens. It uses the processor for `.onnx` models and is much slower. These lines give it away:

```
Failed to load libcublas.so.12: cannot open shared object file
session is using ['CPUExecutionProvider']
```

`--env_info` is misleading here. It says "enabling acceleration" even when the graphics card won't be used.

The fix is a newer ONNX Runtime, in the environment that the tool is installed in:

```bash
~/.conda/envs/audio-separator-dev/bin/python -m pip install onnxruntime-gpu==1.32.0
```

To see which CUDA each one is built for:

```bash
~/.conda/envs/audio-separator-dev/bin/python -c "import torch, onnxruntime as o; print(torch.version.cuda, o.cuda_version)"
```

With 1.32, the `.onnx` test took 1 second instead of 6. It was tested next to the installed packages, without changing them.

## Why not UVR itself?

UVR is hard to run from its source code on Linux. It joins several research projects in one program, and its list of packages fixes many small ones at versions from 2022, but leaves the largest, torch, open. The old and the new drift further apart each month. It also had two problems with its window, described in [[Tkinter with uv's Python]].

UVR also deletes every `.txt` file in its own folder when it starts. Don't keep notes there.

**The lesson for other projects:** fix all versions together, with a lock file. But as shown above, a lock file only repeats a combination. It doesn't prove that the combination works.

## Where it is on disk

- Source code: [python-audio-separator](file:///home/markov/coding/repos/python-audio-separator), an unchanged copy
- Installed in the conda environment [audio-separator-dev](file:///home/markov/.conda/envs/audio-separator-dev), with a link in `~/.local/bin`
