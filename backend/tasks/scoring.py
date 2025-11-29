from datetime import date, datetime
from collections import defaultdict

def urgency_score(due_date):
    today = date.today()
    if not due_date:
        return 0.2
    if isinstance(due_date, str):
        try:
            due_date = datetime.strptime(due_date, "%Y-%m-%d").date()
        except:
            return 0.2
    days_left = (due_date - today).days
    if days_left < 0:
        return 1.0
    if days_left <= 3:
        return 0.9
    if days_left <= 7:
        return 0.7
    if days_left <= 30:
        return 0.4
    return 0.1

def effort_score(hours):
    try:
        h = float(hours)
    except:
        h = 3
    return 1 / (1 + h)

def compute_scores(tasks):
    dep_count = defaultdict(int)
    for t in tasks:
        for d in t.get("dependencies", []):
            dep_count[d] += 1

    max_dep = max(dep_count.values()) if dep_count else 1

    results = []
    for t in tasks:
        u = urgency_score(t.get("due_date"))
        imp = (t.get("importance") or 5) / 10
        eff = effort_score(t.get("estimated_hours"))
        dep = dep_count.get(t.get("id"), 0) / max_dep

        score = (
            0.35 * u +
            0.35 * imp +
            0.15 * eff +
            0.15 * dep
        )

        t["score"] = round(score, 4)
        results.append(t)

    return sorted(results, key=lambda x: x["score"], reverse=True)
