"""Tests for the Windows console-suppression wrapper around subprocess."""

from __future__ import annotations

import subprocess

from cratedig.util import spawn


def test_hidden_kwargs_windows(monkeypatch):
    monkeypatch.setattr(spawn.sys, "platform", "win32")
    assert spawn.hidden_kwargs() == {"creationflags": 0x08000000}


def test_hidden_kwargs_posix(monkeypatch):
    for platform in ("linux", "darwin"):
        monkeypatch.setattr(spawn.sys, "platform", platform)
        assert spawn.hidden_kwargs() == {}


def test_run_adds_flag_on_windows(monkeypatch):
    seen = {}

    def fake_run(cmd, **kwargs):
        seen.update(kwargs)
        return subprocess.CompletedProcess(cmd, 0)

    monkeypatch.setattr(spawn.sys, "platform", "win32")
    monkeypatch.setattr(spawn.subprocess, "run", fake_run)

    spawn.run(["ffmpeg"], stdout=subprocess.PIPE)

    assert seen["creationflags"] == 0x08000000
    assert seen["stdout"] is subprocess.PIPE


def test_caller_creationflags_win(monkeypatch):
    seen = {}

    def fake_popen(cmd, **kwargs):
        seen.update(kwargs)
        return object()

    monkeypatch.setattr(spawn.sys, "platform", "win32")
    monkeypatch.setattr(spawn.subprocess, "Popen", fake_popen)

    spawn.popen(["x"], creationflags=0x00000010)

    assert seen["creationflags"] == 0x00000010
