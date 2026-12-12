"""Styled subtitle burn-in commands for ffmpeg."""

from __future__ import annotations

import subprocess
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class SubtitlePreset:
    font_name: str = "Arial"
    font_size: int = 20
    primary_colour: str = "&HFFFFFF"
    outline_colour: str = "&H80000000"
    back_colour: str = "&H80000000"
    alignment: int = 2
    margin_v: int = 24
    bold: bool = False

    def force_style(self):
        parts = [
            f"FontName={self.font_name}",
            f"FontSize={self.font_size}",
            f"PrimaryColour={self.primary_colour}",
            f"OutlineColour={self.outline_colour}",
            f"BackColour={self.back_colour}",
            f"Alignment={self.alignment}",
            f"MarginV={self.margin_v}",
            f"Bold={1 if self.bold else 0}",
        ]
        return ",".join(parts)


PRESETS = {
    "clean": SubtitlePreset(),
    "karaoke": SubtitlePreset(font_size=22, primary_colour="&H00FFFF00", bold=True, margin_v=32),
    "minimal": SubtitlePreset(
        font_name="DejaVu Sans", font_size=18, outline_colour="&H00000000", margin_v=18
    ),
    "broadcast": SubtitlePreset(
        font_name="Arial",
        font_size=24,
        primary_colour="&HFFFFFF",
        alignment=2,
        margin_v=36,
        bold=True,
    ),
}


def get_preset(name):
    try:
        return PRESETS[name]
    except KeyError:
        raise ValueError(f"unknown subtitle preset: {name}") from None


def escape_subtitle_path(path):
    text = str(path).replace("\\", "/")
    text = text.replace(":", "\\:")
    text = text.replace("'", "\\'")
    text = text.replace(",", "\\,")
    text = text.replace(";", "\\;")
    text = text.replace("[", "\\[")
    text = text.replace("]", "\\]")
    return text


def build_burn_command(video_path, subtitle_path, output_path, preset="clean", encoder="libx264"):
    style = get_preset(preset).force_style()
    filter_arg = f"subtitles='{escape_subtitle_path(subtitle_path)}':force_style='{style}'"
    return [
        "ffmpeg",
        "-y",
        "-i",
        str(video_path),
        "-vf",
        filter_arg,
        "-c:a",
        "copy",
        "-c:v",
        encoder,
        "-preset",
        "medium",
        str(output_path),
    ]


def burn_subtitles(video_path, subtitle_path, output_path, preset="clean", runner=subprocess.run):
    command = build_burn_command(video_path, subtitle_path, output_path, preset)
    result = runner(command, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(result.stderr or "ffmpeg subtitle burn failed")
    return command
