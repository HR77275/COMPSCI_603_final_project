from src.main import main


def test_main_runs(capsys):
    main()
    captured = capsys.readouterr()
    assert "ready" in captured.out.lower()
