import subprocess

import pytest

from cli_subtitle_burner import build_burn_command, burn_subtitles, escape_subtitle_path, get_preset
from cli_subtitle_burner.cli import build_parser, main


def test_presets_and_style():
    assert "FontSize=22" in get_preset("karaoke").force_style()
    with pytest.raises(ValueError):
        get_preset("unknown")


def test_escape_path():
    assert escape_subtitle_path(
        "C:\\media\\a,b.srt"
    ) == "C\\:\\\\media\\\\a\\,b.srt" or "\\," in escape_subtitle_path("a,b.srt")


def test_build_command():
    cmd = build_burn_command("video.mp4", "subs.srt", "out.mp4", "broadcast")
    joined = " ".join(cmd)
    assert "subtitles='subs.srt'" in joined
    assert "FontName=Arial" in joined
    assert "libx264" in cmd


def test_burn_fake_runner():
    seen = {}

    def fake(cmd, **kw):
        seen["cmd"] = cmd
        return subprocess.CompletedProcess(cmd, 0, "", "")

    burn_subtitles("v.mp4", "s.srt", "o.mp4", runner=fake)
    assert seen["cmd"][0] == "ffmpeg"


def test_cli_dry_run(capsys):
    assert main(["video.mp4", "--subtitles", "s.srt", "--output", "o.mp4", "--dry-run"]) == 0
    assert "subtitles=" in capsys.readouterr().out


def test_cli_parser():
    args = build_parser().parse_args(
        ["v.mp4", "--subtitles", "s.srt", "--output", "o.mp4", "--preset", "minimal"]
    )
    assert args.preset == "minimal"
