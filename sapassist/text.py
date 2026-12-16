import math
import re
import unicodedata
from collections import Counter

STOPWORDS = set("""le la les un une des du de d l et ou à a au aux en dans sur pour par avec sans
est sont pas ne ce cette ces je il on qui que quoi y the of and to in is for""".split())


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKD", text.lower())
    return "".join(c for c in text if not unicodedata.combining(c))


def tokenize(text: str) -> list:
    return [t for t in re.findall(r"[a-z0-9]+", normalize(text))
            if t not in STOPWORDS and len(t) > 1]


class TfIdf:
    """TF-IDF + similarité cosinus, sans dépendance externe."""

    def __init__(self, docs: list):
        self.docs = [Counter(tokenize(d)) for d in docs]
        n = len(self.docs)
        df = Counter(t for d in self.docs for t in d)
        self.idf = {t: math.log((1 + n) / (1 + c)) + 1 for t, c in df.items()}
        self.vecs = [self._vec(d) for d in self.docs]

    def _vec(self, counts: Counter) -> dict:
        v = {t: c * self.idf.get(t, 0.0) for t, c in counts.items() if t in self.idf}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
        return {t: x / norm for t, x in v.items()}

    def scores(self, query: str) -> list:
        q = self._vec(Counter(tokenize(query)))
        return [sum(w * d.get(t, 0.0) for t, w in q.items()) for d in self.vecs]
