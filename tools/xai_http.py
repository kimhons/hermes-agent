"""Shared helpers for direct xAI HTTP integrations."""

from __future__ import annotations


def vera_xai_user_agent() -> str:
    """Return a stable Vera-specific User-Agent for xAI HTTP calls."""
    try:
        from vera_cli import __version__
    except Exception:
        __version__ = "unknown"
    return f"Vera-Agent/{__version__}"
