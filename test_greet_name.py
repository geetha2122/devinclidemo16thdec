import pytest

from greet_name import greet, main


def test_greet_returns_greeting_with_name():
    assert greet("Alice") == "Hello, Alice!"


def test_greet_strips_whitespace():
    assert greet("  Bob  ") == "Hello, Bob!"


def test_greet_rejects_empty_name():
    with pytest.raises(ValueError):
        greet("   ")


def test_main_uses_command_line_name(capsys):
    main(["Ada", "Lovelace"])

    captured = capsys.readouterr()

    assert captured.out == "Hello, Ada Lovelace!\n"


def test_main_prompts_when_no_name_given(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda prompt: "Carol")

    main([])

    captured = capsys.readouterr()

    assert captured.out == "Hello, Carol!\n"
