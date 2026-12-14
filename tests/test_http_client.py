from unittest.mock import MagicMock, patch

import requests

from core.http_client import visitar


def test_direccion_con_esquema_no_permitido():
    resultado = visitar("ftp://ejemplo.com")
    assert resultado["error"] is not None
    assert resultado["codigo"] is None


def test_la_web_tarda_demasiado():
    with patch("core.http_client.requests.get", side_effect=requests.exceptions.Timeout):
        resultado = visitar("https://ejemplo.com")
    assert "tardo demasiado" in resultado["error"]


def test_web_correcta():
    falsa = MagicMock()
    falsa.url = "https://ejemplo.com/"
    falsa.status_code = 200
    falsa.headers = {"Server": "nginx"}
    falsa.history = []
    falsa.text = "<html></html>"
    falsa.raw.headers.getlist.return_value = ["sesion=abc; HttpOnly"]

    with patch("core.http_client.requests.get", return_value=falsa):
        resultado = visitar("ejemplo.com")

    assert resultado["error"] is None
    assert resultado["codigo"] == 200
    assert resultado["cabeceras"]["server"] == "nginx"
    assert resultado["cookies"] == ["sesion=abc; HttpOnly"]