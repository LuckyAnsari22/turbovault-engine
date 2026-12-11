"""`--type` falls back to dbt when there is no TTY to prompt on."""

import sys

import pytest
import typer

from engine.cli.commands.generate_cmd import _resolve_output_type


def test_without_a_tty_the_type_defaults_to_dbt(monkeypatch):
    monkeypatch.setattr(sys.stdin, "isatty", lambda: False)
    assert _resolve_output_type(None) == "dbt"


def test_an_explicit_type_is_still_honoured(monkeypatch):
    monkeypatch.setattr(sys.stdin, "isatty", lambda: False)
    assert _resolve_output_type("json") == "json"


def test_an_unknown_type_is_still_rejected():
    with pytest.raises(typer.Exit):
        _resolve_output_type("nope")
