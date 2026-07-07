"""Tests for the Nous-Vera-3/4 non-agentic warning detector.

Prior to this check, the warning fired on any model whose name contained
``"vera"`` anywhere (case-insensitive). That false-positived on unrelated
local Modelfiles such as ``vera-brain:qwen3-14b-ctx16k`` — a tool-capable
Qwen3 wrapper that happens to live under the "vera" tag namespace.

``is_nous_vera_non_agentic`` should only match the actual Nous Research
Vera-3 / Vera-4 chat family.
"""

from __future__ import annotations

import pytest

from vera_cli.model_switch import (
    _VERA_MODEL_WARNING,
    _check_vera_model_warning,
    is_nous_vera_non_agentic,
)


@pytest.mark.parametrize(
    "model_name",
    [
        "NousResearch/Vera-3-Llama-3.1-70B",
        "NousResearch/Vera-3-Llama-3.1-405B",
        "vera-3",
        "Vera-3",
        "vera-4",
        "vera-4-405b",
        "vera_4_70b",
        "openrouter/vera3:70b",
        "openrouter/nousresearch/vera-4-405b",
        "NousResearch/Vera3",
        "vera-3.1",
    ],
)
def test_matches_real_nous_vera_chat_models(model_name: str) -> None:
    assert is_nous_vera_non_agentic(model_name), (
        f"expected {model_name!r} to be flagged as Nous Vera 3/4"
    )
    assert _check_vera_model_warning(model_name) == _VERA_MODEL_WARNING


@pytest.mark.parametrize(
    "model_name",
    [
        # Kyle's local Modelfile — qwen3:14b under a custom tag
        "vera-brain:qwen3-14b-ctx16k",
        "vera-brain:qwen3-14b-ctx32k",
        "vera-honcho:qwen3-8b-ctx8k",
        # Plain unrelated models
        "qwen3:14b",
        "qwen3-coder:30b",
        "qwen2.5:14b",
        "claude-opus-4-6",
        "anthropic/claude-sonnet-4.5",
        "gpt-5",
        "openai/gpt-4o",
        "google/gemini-2.5-flash",
        "deepseek-chat",
        # Non-chat Vera models we don't warn about
        "vera-llm-2",
        "vera2-pro",
        "nous-vera-2-mistral",
        # Edge cases
        "",
        "vera",  # bare "vera" isn't the 3/4 family
        "vera-brain",
        "brain-vera-3-impostor",  # "3" not preceded by /: boundary
    ],
)
def test_does_not_match_unrelated_models(model_name: str) -> None:
    assert not is_nous_vera_non_agentic(model_name), (
        f"expected {model_name!r} NOT to be flagged as Nous Vera 3/4"
    )
    assert _check_vera_model_warning(model_name) == ""


def test_none_like_inputs_are_safe() -> None:
    assert is_nous_vera_non_agentic("") is False
    # Defensive: the helper shouldn't crash on None-ish falsy input either.
    assert _check_vera_model_warning("") == ""
