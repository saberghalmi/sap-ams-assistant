from datetime import timedelta
import pytest
from sapassist.assistant import Assistant
from sapassist.reports import summary, to_csv
from sapassist.store import Store, now

A = Assistant()


def make():
    s = Store()
    s.add("Prix manquant", "commande client sans prix", A.analyze("prix manquant commande client"))
    s.add("Stock négatif", "urgent production stock négatif", A.analyze("urgent production stock négatif MMBE"))
    return s


def test_ajout_et_statut():
    s = make()
    assert len(s.list()) == 2 and s.list(module="SD")
    t = s.set_status(1, "resolved")
    assert t["status"] == "resolved" and t["closed_at"]


def test_statut_invalide():
    with pytest.raises(ValueError):
        make().set_status(1, "nimporte")


def test_sla_depasse():
    s = Store()
    t = s.add("x", "urgent production arret", A.analyze("urgent production arret"),
              created_at=now() - timedelta(hours=10))
    assert t["priority"] == "P1" and Store.sla_breached(t)


def test_rapport_et_csv():
    s = make()
    r = summary(s)
    assert r["total"] == 2 and r["open"] == 2 and r["sla_compliance_pct"] == 100.0
    assert to_csv(s).splitlines()[0].startswith("id,title,module")
