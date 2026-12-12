"""Styled subtitle burn-in with ffmpeg."""

from .core import (
    PRESETS,
    SubtitlePreset,
    build_burn_command,
    burn_subtitles,
    escape_subtitle_path,
    get_preset,
)

__version__ = "0.1.0"
__all__ = [
    "PRESETS",
    "SubtitlePreset",
    "build_burn_command",
    "burn_subtitles",
    "escape_subtitle_path",
    "get_preset",
]
