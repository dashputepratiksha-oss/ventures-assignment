from difflib import SequenceMatcher

def similarity(a,b):
    return SequenceMatcher(None, a, b).ratio()

def retrieve(query, pyramid):
    best  = " "
    best_score = 0

    for item in pyramid:
        for value in item.values():
            if isinstance(value, list):
                value = " ".join(value)
                score = similarity(query.lower(),
                                   value.lower())
                if score > best_score:
                    best_score = score
                    best = value
    return best