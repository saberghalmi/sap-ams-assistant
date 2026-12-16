"""Analyse d'un ticket : module SAP, priorité, niveau de support, solutions proposées."""
from dataclasses import dataclass, asdict
from .kb import ARTICLES
from .text import TfIdf, normalize

MODULE_KEYWORDS = {
    "SD": ["commande client", "livraison", "facture client", "facturation", "prix", "va01", "va02", "vl01n", "vf01", "client", "devis"],
    "MM": ["commande d'achat", "achat", "fournisseur", "entree de marchandises", "migo", "miro", "me21n", "article", "stock", "gr/ir"],
    "WM": ["entrepot", "ordre de transfert", "emplacement", "picking", "lt12", "lt24"],
    "LE": ["transport", "expedition", "point d'expedition", "sortie de marchandises"],
    "FI-CO": ["compte", "comptabilisation", "centre de couts", "imputation", "fi", "co", "periode comptable"],
}
P1_WORDS = ["production", "urgent", "bloquant", "critique", "tous les utilisateurs", "plus aucun", "arret"]
P2_WORDS = ["impossible", "erreur", "bloque", "bloquee", "echec"]
SLA_HOURS = {"P1": 4, "P2": 8, "P3": 24}
CONFIDENCE_THRESHOLD = 0.25


@dataclass
class Analysis:
    module: str
    priority: str
    level: str
    confidence: float
    suggestions: list
    draft_reply: str

    def to_dict(self):
        return asdict(self)


class Assistant:
    def __init__(self, articles=None):
        self.articles = list(articles or ARTICLES)
        self.index = TfIdf([f"{a.title} {a.symptoms} {' '.join(a.tcodes)}" for a in self.articles])

    def classify_module(self, text: str) -> str:
        t = normalize(text)
        scores = {m: sum(t.count(normalize(k)) for k in kws) for m, kws in MODULE_KEYWORDS.items()}
        best = max(scores, key=scores.get)
        return best if scores[best] > 0 else "SD"

    @staticmethod
    def priority(text: str) -> str:
        t = normalize(text)
        if any(w in t for w in P1_WORDS):
            return "P1"
        if any(w in t for w in P2_WORDS):
            return "P2"
        return "P3"

    def suggest(self, text: str, top: int = 3) -> list:
        scored = sorted(zip(self.index.scores(text), self.articles), key=lambda x: -x[0])[:top]
        return [{"article": a.id, "title": a.title, "module": a.module, "score": round(s, 3),
                 "tcodes": list(a.tcodes), "steps": list(a.steps), "level": a.level}
                for s, a in scored if s > 0]

    def analyze(self, text: str) -> Analysis:
        sugg = self.suggest(text)
        module = sugg[0]["module"] if sugg and sugg[0]["score"] >= CONFIDENCE_THRESHOLD \
            else self.classify_module(text)
        prio = self.priority(text)
        confidence = sugg[0]["score"] if sugg else 0.0
        level = sugg[0]["level"] if sugg and confidence >= CONFIDENCE_THRESHOLD else "N2"
        if prio == "P1":
            level = "N2"
        return Analysis(module, prio, level, round(confidence, 3), sugg, self.draft(module, prio, level, sugg))

    @staticmethod
    def draft(module, prio, level, sugg) -> str:
        if sugg and level == "N1":
            s = sugg[0]
            steps = "\n".join(f"{i}. {x}" for i, x in enumerate(s["steps"], 1))
            return (f"Bonjour,\nVotre demande concerne le module {module}. Piste de résolution "
                    f"({s['article']}) :\n{steps}\nTransactions utiles : {', '.join(s['tcodes'])}.\n"
                    "Merci de nous confirmer si le problème persiste.")
        return (f"Bonjour,\nVotre demande ({module}, priorité {prio}) est transmise au support N2 "
                f"(délai cible : {SLA_HOURS[prio]} h). Nous revenons vers vous rapidement.")
