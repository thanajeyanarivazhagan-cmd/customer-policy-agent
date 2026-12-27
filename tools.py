from datetime import date
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from db import get_order, save_ticket, setup

setup()  # creates orders.db on first run

SECTIONS = []
for path in sorted((Path(__file__).parent / "policies").glob("*.md")):
    for block in path.read_text(encoding="utf-8").split("\n## ")[1:]:
        title, body = block.split("\n", 1)
        SECTIONS.append({"source": f"{path.stem} > {title}", "text": body.strip()})

vectorizer = TfidfVectorizer(stop_words="english")
matrix = vectorizer.fit_transform([s["source"] + " " + s["text"] for s in SECTIONS])


def search_policy(query: str) -> list[dict]:
    """Search shop policies. The query must be in English."""
    scores = cosine_similarity(vectorizer.transform([query]), matrix)[0]
    ranked = sorted(zip(scores, range(len(SECTIONS))), reverse=True)[:3]
    return [SECTIONS[i] for score, i in ranked if score > 0]


def check_order(order_id: str) -> dict:
    """Get the status of an order by its ID, for example A1001."""
    return get_order(order_id.strip().upper()) or {"error": "order not found"}


def check_refund_window(order_id: str) -> dict:
    """Check if an order is still inside the 14-day refund window. It does not check item condition."""
    order = check_order(order_id)
    if "error" in order:
        return order
    if not order["delivered_on"]:
        return {"within_window": False, "reason": "not delivered yet"}
    days = (date.today() - date.fromisoformat(order["delivered_on"])).days
    return {"within_window": days <= 14, "days_since_delivery": days}


def create_ticket(question: str) -> dict:
    """Pass a question to a human agent. Use only after the customer agrees."""
    return {"ticket_id": save_ticket(question)}