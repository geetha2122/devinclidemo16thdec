from greeting import main


def test_main_prints_expected_greeting(capsys):
    main()

    captured = capsys.readouterr()

    assert captured.out == "Hello! Welcome to the greeting program.\n"
    assert captured.err == ""


def test_main_prints_single_line(capsys):
    main()

    captured = capsys.readouterr()

    assert len(captured.out.splitlines()) == 1


def test_main_greeting_contains_welcome_message(capsys):
    main()

    captured = capsys.readouterr()

    assert "Hello" in captured.out
    assert "Welcome" in captured.out
