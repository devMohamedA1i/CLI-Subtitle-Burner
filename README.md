# cli-subtitle-burner

Burn styled SRT/ASS captions onto video using reusable font, margin, colour, and highlight presets.

Built in Python for developer CLI workflows and media automation—fast, scriptable, and offline-testable.

## Problem

Burned captions need consistent styling across exports. Editing ASS style blocks per file is error-prone. This tool builds escaped ffmpeg subtitle filters from named presets.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

ffmpeg must be available on `PATH`.

2. Burn captions with the clean preset:

```bash
cli-subtitle-burner lecture.mp4 --subtitles lecture.srt --output lecture-captioned.mp4 --preset clean
```

3. Preview a highlighted preset:

```bash
cli-subtitle-burner lecture.mp4 --subtitles lecture.srt --output lecture-captioned.mp4 --preset karaoke --dry-run
```

## Architecture

Presets encode font, size, colours, alignment, margins, and bold weight as ASS `force_style` values. Paths are escaped for ffmpeg filter parsing. The command copies audio and re-encodes video with libx264 by default.

## Usage

```python
from cli_subtitle_burner import build_burn_command

print(build_burn_command("in.mp4", "subs.srt", "out.mp4", "broadcast"))
```

CLI flags: `--subtitles PATH`, `--output/-o PATH`, `--preset {broadcast,clean,karaoke,minimal}`, `--encoder`, `--dry-run`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
