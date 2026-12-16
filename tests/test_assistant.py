import pytest
from sapassist.assistant import Assistant

A = Assistant()


@pytest.mark.parametrize("text,module", [
    ("Prix à zéro dans la commande client, condition de prix introuvable", "SD"),
    ("Impossible de créer la commande d'achat ME21N, article non étendu au site", "MM"),
    ("Écart GR/IR et facture fournisseur bloquée dans MIRO", "MM"),
    ("Ordre de transfert non confirmé dans l'entrepôt", "WM"),
    ("Compte non déterminé lors de la comptabilisation", "FI-CO"),
])
def test_module_et_suggestion(text, module):
    r = A.analyze(text)
    assert r.module == module
    assert r.suggestions and r.suggestions[0]["tcodes"]


def test_priorite():
    assert A.priority("Blocage en production, urgent") == "P1"
    assert A.priority("Erreur à la création") == "P2"
    assert A.priority("Question sur un rapport") == "P3"


def test_p1_toujours_n2():
    assert A.analyze("Urgent en production : prix manquant dans la commande client").level == "N2"


def test_n1_si_article_n1_et_confiance():
    r = A.analyze("Prix manquant dans la commande client")
    assert r.level == "N1" and "VK" in " ".join(r.suggestions[0]["tcodes"])
    assert "Piste de résolution" in r.draft_reply


def test_inconnu_va_en_n2():
    r = A.analyze("zzz qqq www")
    assert r.level == "N2" and r.suggestions == []
