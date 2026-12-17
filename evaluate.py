from app import load, embed, get_key, THRESHOLD

train, test = load("data.csv"), load("test.csv")
key = get_key()
sims = embed([r["text"] for r in test], key) @ embed([r["text"] for r in train], key).T

def ok(label, pred):
    return pred == label or (label == "genuine" and pred == "no_match")

words = [set(r["text"].lower().split()) for r in train]
model = keyword = 0
for row, s in zip(test, sims):
    i = int(s.argmax())
    pred = train[i]["label"] if s[i] >= THRESHOLD else "no_match"
    w = set(row["text"].lower().split())
    overlap = [len(w & t) for t in words]
    base = train[overlap.index(max(overlap))]["label"] if max(overlap) else "no_match"
    model += ok(row["label"], pred)
    keyword += ok(row["label"], base)
    print(f"{row['label']:15} -> {pred:15} {s[i]:.2f}")
print(f"Param 2: {model}/{len(test)}   Keyword search: {keyword}/{len(test)}")
