from utils import get_book_details, get_user_choice


def test_get_user_choice_returns_valid_choice(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: " 3 ")

    assert get_user_choice() == "3"


def test_get_user_choice_reprompts_on_empty_input(monkeypatch, capsys):
    inputs = iter(["", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert get_user_choice() == "2"
    output = capsys.readouterr().out
    assert "No input detected" in output


def test_get_user_choice_reprompts_on_non_numeric_input(monkeypatch, capsys):
    inputs = iter(["abc", "5"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert get_user_choice() == "5"
    output = capsys.readouterr().out
    assert "Invalid input" in output


def test_get_book_details_reprompts_on_empty_title(monkeypatch, capsys):
    inputs = iter(["", "Dune", "Frank Herbert", "1965"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    title, author, year = get_book_details()

    assert title == "Dune"
    assert author == "Frank Herbert"
    assert year == 1965
    output = capsys.readouterr().out
    assert "Title cannot be empty" in output
