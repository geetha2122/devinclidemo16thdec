from hello import main


def test_main_prints_hello(capsys):
    main()

    captured = capsys.readouterr()

    assert captured.out == "Hello\n"
    assert captured.err == ""
