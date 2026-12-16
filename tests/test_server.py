import json
import threading
import urllib.error
import urllib.request
import pytest
from sapassist.assistant import Assistant
from sapassist.server import make_server
from sapassist.store import Store


@pytest.fixture()
def base():
    srv = make_server(Store(), Assistant(), port=0)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{srv.server_address[1]}"
    srv.shutdown()


def call(url, data=None):
    req = urllib.request.Request(url, json.dumps(data).encode() if data is not None else None,
                                 {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()


def test_cycle_complet(base):
    code, body = call(base + "/tickets", {"title": "Prix manquant", "description": "commande client sans prix"})
    assert code == 201 and json.loads(body)["analysis"]["module"] == "SD"
    assert call(base + "/tickets/1/status", {"status": "closed"})[0] == 200
    assert json.loads(call(base + "/report")[1])["total"] == 1
    assert call(base + "/report.csv")[1].startswith("id,")
    assert "Tableau de bord" in call(base + "/")[1]


def test_erreurs(base):
    assert call(base + "/tickets", {"title": ""})[0] == 422
    assert call(base + "/tickets/99/status", {"status": "closed"})[0] == 404
    assert call(base + "/inconnu")[0] == 404
