import sqlite3
from datetime import datetime, timezone
from .assistant import SLA_HOURS

SCHEMA = """CREATE TABLE IF NOT EXISTS tickets(
 id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, description TEXT NOT NULL,
 module TEXT NOT NULL, priority TEXT NOT NULL, level TEXT NOT NULL,
 status TEXT NOT NULL DEFAULT 'open', confidence REAL, created_at TEXT NOT NULL, closed_at TEXT)"""
STATUSES = ("open", "in_progress", "resolved", "closed")


def now() -> datetime:
    return datetime.now(timezone.utc)


class Store:
    def __init__(self, path=":memory:"):
        self.db = sqlite3.connect(path, check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.db.execute(SCHEMA)

    def add(self, title, description, analysis, created_at=None) -> dict:
        ts = (created_at or now()).isoformat()
        cur = self.db.execute(
            "INSERT INTO tickets(title,description,module,priority,level,confidence,created_at) VALUES(?,?,?,?,?,?,?)",
            (title, description, analysis.module, analysis.priority, analysis.level, analysis.confidence, ts))
        self.db.commit()
        return self.get(cur.lastrowid)

    def get(self, tid):
        r = self.db.execute("SELECT * FROM tickets WHERE id=?", (tid,)).fetchone()
        return dict(r) if r else None

    def list(self, status=None, module=None):
        q, args = "SELECT * FROM tickets WHERE 1=1", []
        if status:
            q += " AND status=?"; args.append(status)
        if module:
            q += " AND module=?"; args.append(module)
        return [dict(r) for r in self.db.execute(q + " ORDER BY id", args)]

    def set_status(self, tid, status):
        if status not in STATUSES:
            raise ValueError(f"statut invalide : {status}")
        closed = now().isoformat() if status in ("resolved", "closed") else None
        self.db.execute("UPDATE tickets SET status=?, closed_at=? WHERE id=?", (status, closed, tid))
        self.db.commit()
        return self.get(tid)

    @staticmethod
    def sla_breached(t: dict, ref=None) -> bool:
        created = datetime.fromisoformat(t["created_at"])
        end = datetime.fromisoformat(t["closed_at"]) if t["closed_at"] else (ref or now())
        return (end - created).total_seconds() > SLA_HOURS[t["priority"]] * 3600
