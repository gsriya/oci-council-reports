"""Turn a free-text council report into a category, department and priority."""

CATEGORIES = {
    "roads": ["pothole", "road", "pavement", "kerb", "tarmac", "crack"],
    "waste": ["fly-tipping", "fly tipping", "dumped", "rubbish", "bin", "litter", "mattress"],
    "street lighting": ["streetlight", "street light", "lamp", "light out", "dark"],
    "graffiti": ["graffiti", "tag", "spray"],
    "flooding": ["flood", "drain", "blocked gully", "water", "leak"],
    "noise": ["noise", "loud", "music", "party"],
}
DEPARTMENT = {
    "roads": "Highways", "waste": "Environmental Services", "street lighting": "Highways",
    "graffiti": "Environmental Services", "flooding": "Highways", "noise": "Environmental Health",
    "other": "Customer Services",
}
DANGER = ["danger", "injur", "fell", "fall", "child", "school", "wheelchair", "exposed wire",
          "sparking", "blocking", "deep", "flooding house"]


def classify(text):
    t = text.lower()
    scores = {c: sum(w in t for w in words) for c, words in CATEGORIES.items()}
    best = max(scores, key=scores.get)
    category = best if scores[best] > 0 else "other"
    danger = sum(w in t for w in DANGER)
    priority = "urgent" if danger >= 1 else "normal"
    # if two categories tie, a person should check it
    top = sorted(scores.values(), reverse=True)
    review = category == "other" or (top[0] > 0 and top[0] == top[1])
    return {"category": category, "department": DEPARTMENT[category],
            "priority": priority, "needs_review": review}
