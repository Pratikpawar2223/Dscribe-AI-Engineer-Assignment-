def find_pending_results(text):
    pending = []
    for word in ["pending", "awaited"]:
        if word.lower() in text.lower():
            pending.append(word)
    return pending

def detect_conflicts(text):
    return []
