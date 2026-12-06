import math
import re
from collections import Counter

from ..db import connect


def _tokens(text: str) -> list[str]:
    return re.findall(r"[\w\u4e00-\u9fff]+", text.lower())


def add_entry(db_path: str, question: str, answer: str, keywords: str = "") -> int:
    with connect(db_path) as conn:
        cur = conn.execute("INSERT INTO kb_entries(question,answer,keywords) VALUES(?,?,?)", (question, answer, keywords))
        return int(cur.lastrowid or 0)


def search(db_path: str, query: str, limit: int = 5) -> list[dict]:
    with connect(db_path) as conn:
        entries = [dict(r) for r in conn.execute("SELECT * FROM kb_entries")]
    if not entries:
        return []
    q = Counter(_tokens(query))
    docs = [Counter(_tokens(e["question"] + " " + e["keywords"] + " " + e["answer"])) for e in entries]
    n = len(entries)
    scored = []
    for e, d in zip(entries, docs, strict=True):
        score = 0.0
        for term, qtf in q.items():
            if term in d:
                idf = math.log((n + 1) / (1 + sum(1 for x in docs if term in x))) + 1
                score += qtf * d[term] * idf
        if score > 0:
            scored.append({**e, "score": round(score, 3)})
    return sorted(scored, key=lambda x: -x["score"])[:limit]


def suggest_reply(db_path: str, query: str) -> dict:
    hits = search(db_path, query, limit=1)
    if not hits:
        return {"query": query, "suggestion": "", "source_id": None, "requires_approval": True, "status": "NOT_RUN"}
    return {"query": query, "suggestion": hits[0]["answer"], "source_id": hits[0]["id"],
            "requires_approval": True, "status": "OK"}
