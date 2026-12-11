#!/usr/bin/env python3
"""Stickman Studio — a free, local MCP server (stdio) for this project.

Tools let Claude (or any MCP client) read the script, render preview stills and render the final
9:16 video without any paid API.  Registered in the repo's .mcp.json.
"""
import glob, os, subprocess, sys
try:
    from mcp.server.mcpserver import MCPServer as FastMCP   # mcp >= 2
except ImportError:
    from mcp.server.fastmcp import FastMCP                  # mcp 1.x

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = {"v5": "make_video_v5.py", "v3": "make_video_v3.py", "v2": "make_video_v2.py", "short": "make_short.py", "v1": "make_video.py"}
mcp = FastMCP("stickman-studio")


def _run(args, timeout):
    p = subprocess.run([sys.executable] + args, cwd=HERE, capture_output=True, text=True, timeout=timeout)
    return (p.stdout[-3000:] + ("\nSTDERR:\n" + p.stderr[-2000:] if p.returncode else "")).strip()


@mcp.tool()
def list_versions() -> dict:
    """List the video projects (render scripts) in this studio."""
    return {k: v for k, v in SCRIPTS.items() if os.path.exists(os.path.join(HERE, v))}


@mcp.tool()
def get_script(version: str = "v5") -> str:
    """Return the voice-over script (SCENES block) of a version so it can be reviewed or rewritten."""
    src = open(os.path.join(HERE, SCRIPTS[version]), encoding="utf-8").read()
    a = src.index("SCENES = ["); b = src.index("\n]\n", a) + 3
    return src[a:b]


@mcp.tool()
def render_preview(version: str = "v5") -> list[str]:
    """Render still preview frames (one per voice line) and return their file paths."""
    _run([SCRIPTS[version], "--preview"], 900)
    build = {"v5": "build_v5", "v3": "build_v3", "v2": "build_v2", "short": "build_short", "v1": "build"}[version]
    return sorted(glob.glob(os.path.join(HERE, build, "prev_*.png")))


@mcp.tool()
def render_video(version: str = "v5") -> str:
    """Render the full video with voice, music and SFX (takes a few minutes). Returns the log tail."""
    return _run([SCRIPTS[version]], 3600)


@mcp.tool()
def list_outputs() -> list[str]:
    """List finished videos in output/."""
    return sorted(glob.glob(os.path.join(HERE, "output", "*.mp4")))


if __name__ == "__main__":
    mcp.run()
