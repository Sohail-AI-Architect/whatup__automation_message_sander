from unittest.mock import patch
import pytest
import main


def test_preview(capsys):
    with patch("main.send_whatsapp") as send:
        main.main([])
        send.assert_not_called()
    assert "Preview only" in capsys.readouterr().out


def test_validation():
    assert "a%26b" in main.message_url("12025550101", "a&b")
    with pytest.raises(ValueError):
        main.message_url("invalid", "hello")
