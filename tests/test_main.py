from main import parse_polynomial
from main import multiply_polynomial
from main import step_polynomial
from main import main
import pytest
import sys

def test_parse_valid_polynomial():
    assert parse_polynomial("1*2*3") == [1.0, 2.0, 3.0]
    assert parse_polynomial("42") == [42.0]
    assert parse_polynomial("-1.5*0*5") == [-1.5, 0.0, 5.0]

def test_parse_empty_part_error():
    with pytest.raises(SystemExit) as e:
        parse_polynomial("1**2")
    assert e.value.code == 84

def test_parse_invalid_string_error():
    with pytest.raises(SystemExit) as e:
        parse_polynomial("1*abc*3")
    assert e.value.code == 84

def test_multiply_polynomial_simple():
    p = [1, 2]
    q = [1, 1]
    assert multiply_polynomial(p, q) == [1, 3, 2]


def test_multiply_polynomial_constant():
    p = [2]
    q = [3]
    assert multiply_polynomial(p, q) == [6]


def test_multiply_polynomial_zero():
    p = [0]
    q = [1, 2, 3]
    assert multiply_polynomial(p, q) == [0, 0, 0]


def test_step_polynomial_output(capsys):
    total_num = [1]
    total_den = [1]

    step_polynomial(total_num, total_den)

    captured = capsys.readouterr()
    lines = captured.out.strip().split("\n")

    assert lines[0] == "0.000 -> 1.00000"
    assert lines[-1] == "1.000 -> 1.00000"
    assert len(lines) == 1001


def test_step_polynomial_division_by_zero():
    total_num = [1]
    total_den = [0]

    with pytest.raises(SystemExit) as e:
        step_polynomial(total_num, total_den)

    assert e.value.code == 84

def test_main_help(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["transfer.py", "-h"])

    with pytest.raises(SystemExit) as e:
        main()

    captured = capsys.readouterr()

    assert e.value.code == 0
    assert "USAGE" in captured.out
    assert "./107transfer [num den]+" in captured.out
    assert "DESCRIPTION" in captured.out
    

def test_main_invalid_args(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["107transfer"])

    with pytest.raises(SystemExit) as e:
        main()

    assert e.value.code == 84


def test_main_valid(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["107transfer", "1", "1"])

    main()

    captured = capsys.readouterr()
    lines = captured.out.strip().split("\n")

    assert len(lines) == 1001
    assert lines[0].startswith("0.000")
    