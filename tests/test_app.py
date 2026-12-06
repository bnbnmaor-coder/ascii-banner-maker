'''UNITEST'''
import pytest


from app import main, make_banner


def test_banner_is_not_empty():
    assert make_banner("Hi").strip() != ""


def test_banner_is_multiline():
    assert len(make_banner("Hi").splitlines()) > 1


def test_empty_text_raises():
    with pytest.raises(ValueError):
        make_banner("   ")


def test_main_prints_banner(capsys):
    assert main(["Hi"]) == 0
    assert capsys.readouterr().out.strip() != ""


def test_main_without_arguments_returns_error(capsys):
    assert main([]) == 1
    assert "Usage" in capsys.readouterr().out
