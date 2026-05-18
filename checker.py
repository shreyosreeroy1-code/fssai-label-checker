# checker.py
from additives_data import ADDITIVES

def check_label(ingredients_input):
    """
    Takes a raw string of ingredients from the user.
    Returns a list of result dicts.
    """
    # Split by comma, clean whitespace, lowercase
    items = [i.strip().lower() for i in ingredients_input.split(",")]

    results = []

    for item in items:
        if item == "":
            continue

        if item in ADDITIVES:
            data = ADDITIVES[item]
            results.append({
                "ingredient": item.title(),
                "status":     data["status"],
                "category":   data["category"],
                "limit":      data["limit"],
                "risk":       data["risk"],
                "found":      True
            })
        else:
            results.append({
                "ingredient": item.title(),
                "status":     "NOT IN DATABASE",
                "category":   "—",
                "limit":      "—",
                "risk":       "Manual verification needed",
                "found":      False
            })

    return results


def summarize(results):
    """
    Returns count of banned, restricted, permitted items.
    """
    summary = {"BANNED": 0, "RESTRICTED": 0, "PERMITTED": 0, "NOT IN DATABASE": 0}
    for r in results:
        status = r["status"]
        if status in summary:
            summary[status] += 1
    return summary