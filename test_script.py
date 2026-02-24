import builtins
from io import StringIO
import pytest
import script


def test_average_gdp():
    data = {"United States": [10, 20, 30]}
    res = script.calc_average_gdp(data)
    assert res["United States"] == 20


def test_average_gdp_sorted():
    data = {"United States": [10], "China": [20]}
    res = script.calc_average_gdp(data)
    assert list(res.keys())[0] == "China"


def test_if_input_success(monkeypatch, capsys):
    fake_csv = "c,y,g\nUnited States,2020,10\nUnited States,2021,20\n"

    def fake_open(name, *args, **kwargs):
        return StringIO(fake_csv)

    monkeypatch.setattr(builtins, "open", fake_open)
    monkeypatch.setattr(
        "sys.argv",
        ["prog.py", "--files", "a.csv", "--report", "average_gdp"],
    )

    script.main()

    out = capsys.readouterr().out
    assert "United States" in out
    assert "15.00" in out


def test_if_unknown_report(monkeypatch, capsys):
    fake_csv = "c,y,g\nUnited States,2020,10\n"

    def fake_open(name, *args, **kwargs):
        return StringIO(fake_csv)

    monkeypatch.setattr(builtins, "open", fake_open)
    monkeypatch.setattr(
        "sys.argv",
        ["prog.py", "--files", "a.csv", "--report", "bad"],
    )

    script.main()

    out = capsys.readouterr().out
    assert "Отчёта с таким названием нету!" in out


def test_if_missing_file(monkeypatch):
    monkeypatch.setattr(
        "sys.argv",
        ["prog.py", "--files", "missing.csv", "--report", "average_gdp"],
    )

    with pytest.raises(FileNotFoundError):
        script.main()