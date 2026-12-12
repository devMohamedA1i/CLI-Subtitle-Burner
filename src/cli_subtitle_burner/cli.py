"""CLI for cli-subtitle-burner."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import PRESETS, build_burn_command, burn_subtitles


def build_parser():
    p = argparse.ArgumentParser(
        prog="cli-subtitle-burner",
        description="Burn styled SRT/ASS captions onto video with ffmpeg.",
    )
    p.add_argument("video", type=Path)
    p.add_argument("--subtitles", type=Path, required=True)
    p.add_argument("--output", "-o", type=Path, required=True)
    p.add_argument("--preset", choices=sorted(PRESETS), default="clean")
    p.add_argument("--encoder", default="libx264")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        if args.dry_run:
            command = build_burn_command(
                args.video, args.subtitles, args.output, args.preset, args.encoder
            )
            print(json.dumps({"command": command}) if args.json else " ".join(command))
            return 0
        burn_subtitles(args.video, args.subtitles, args.output, args.preset)
        print(f"wrote {args.output}")
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
