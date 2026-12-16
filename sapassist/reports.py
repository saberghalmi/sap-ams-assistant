import csv
import io
from collections import Counter
from .store import Store


def summary(store: Store) -> dict:
    ts = store.list()
    open_ts = [t for t in ts if t["status"] in ("open", "in_progress")]
    breached = [t["id"] for t in ts if Store.sla_breached(t)]
    return {
        "total": len(ts),
        "open": len(open_ts),
        "by_module": dict(Counter(t["module"] for t in ts)),
        "by_priority": dict(Counter(t["priority"] for t in ts)),
        "by_status": dict(Counter(t["status"] for t in ts)),
        "by_level": dict(Counter(t["level"] for t in ts)),
        "sla_breached": breached,
        "sla_compliance_pct": round(100 * (1 - len(breached) / len(ts)), 1) if ts else 100.0,
    }


def to_csv(store: Store) -> str:
    out = io.StringIO()
    cols = ["id", "title", "module", "priority", "level", "status", "created_at", "closed_at"]
    w = csv.DictWriter(out, fieldnames=cols, extrasaction="ignore")
    w.writeheader()
    w.writerows(store.list())
    return out.getvalue()
