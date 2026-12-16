"""API JSON + tableau de bord HTML (bibliothèque standard uniquement)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .assistant import Assistant
from .reports import summary, to_csv
from .store import Store

DASH = """<!doctype html><meta charset=utf-8><title>SAP AMS Assistant</title>
<style>body{font:15px Arial;margin:2rem;max-width:760px}td,th{padding:4px 10px;border-bottom:1px solid #ddd}</style>
<h1>Tableau de bord AMS</h1><pre id=s>chargement…</pre><table id=t></table>
<script>fetch('/report').then(r=>r.json()).then(j=>s.textContent=JSON.stringify(j,null,2));
fetch('/tickets').then(r=>r.json()).then(a=>t.innerHTML='<tr><th>#<th>Titre<th>Module<th>Prio<th>Niveau<th>Statut</tr>'+
a.map(x=>`<tr><td>${x.id}<td>${x.title}<td>${x.module}<td>${x.priority}<td>${x.level}<td>${x.status}</tr>`).join(''))</script>"""


def make_server(store: Store, assistant: Assistant, host="127.0.0.1", port=8000):
    class H(BaseHTTPRequestHandler):
        def _send(self, code, body, ctype="application/json"):
            data = body.encode() if isinstance(body, str) else body
            self.send_response(code)
            self.send_header("Content-Type", ctype + "; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, *a):
            pass

        def do_GET(self):
            if self.path == "/":
                self._send(200, DASH, "text/html")
            elif self.path == "/tickets":
                self._send(200, json.dumps(store.list()))
            elif self.path == "/report":
                self._send(200, json.dumps(summary(store)))
            elif self.path == "/report.csv":
                self._send(200, to_csv(store), "text/csv")
            else:
                self._send(404, json.dumps({"error": "introuvable"}))

        def do_POST(self):
            n = int(self.headers.get("Content-Length", 0))
            try:
                body = json.loads(self.rfile.read(n) or b"{}")
            except ValueError:
                return self._send(400, json.dumps({"error": "JSON invalide"}))
            if self.path == "/tickets":
                title, desc = body.get("title", "").strip(), body.get("description", "").strip()
                if not title or not desc:
                    return self._send(422, json.dumps({"error": "title et description requis"}))
                a = assistant.analyze(f"{title}. {desc}")
                t = store.add(title, desc, a)
                self._send(201, json.dumps({"ticket": t, "analysis": a.to_dict()}))
            elif self.path.startswith("/tickets/") and self.path.endswith("/status"):
                try:
                    tid = int(self.path.split("/")[2])
                    if not store.get(tid):
                        return self._send(404, json.dumps({"error": "ticket introuvable"}))
                    self._send(200, json.dumps(store.set_status(tid, body.get("status", ""))))
                except ValueError as e:
                    self._send(422, json.dumps({"error": str(e)}))
            else:
                self._send(404, json.dumps({"error": "introuvable"}))

    return ThreadingHTTPServer((host, port), H)
