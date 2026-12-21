import json, sys, re, html, difflib, os
sys.path.insert(0, os.path.dirname(__file__))
import bank_a, bank_b
mods = [getattr(bank_a, f"M{i}") for i in range(1, 8)] + [getattr(bank_b, f"M{i}") for i in range(8, 16)]
out = []
for mi, (title, week, topic, qs) in enumerate(mods, 1):
    for qi, q in enumerate(qs, 1):
        rec = {"id": f"m{mi:02d}-{qi:02d}", "module": mi, "moduleTitle": title, "week": week, "topic": topic,
               "exams": ["midterm", "final"] if week <= 4 else ["final"], "q": q[0], "explain": q[2]}
        if isinstance(q[1], bool):
            rec["choices"] = ["True", "False"]; rec["answer"] = 0 if q[1] else 1; rec["tf"] = True
        else:
            assert len(q[1]) == 4 and len(set(q[1])) == 4, q[0]
            rec["choices"] = q[1]; rec["answer"] = 0
        out.append(rec)
# originality check against the real bank (kept outside the site folder)
if len(sys.argv) > 1:
    d = json.load(open(sys.argv[1]))
    t = lambda h: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h or ""))).strip().lower()
    orig = [t(e["body"]) for b in d for e in b["entries"]]
    worst = sorted(((max(difflib.SequenceMatcher(None, r["q"].lower(), o).ratio() for o in orig), r["id"], r["q"]) for r in out), reverse=True)[:8]
    for w in worst: print(f"{w[0]:.2f} {w[1]} {w[2][:90]}")
js = "window.QUESTIONS = " + json.dumps(out, ensure_ascii=False, indent=0) + ";\n"
open(os.path.join(os.path.dirname(__file__), "..", "questions.js"), "w").write(js)
from collections import Counter
print(len(out), "questions", dict(Counter(r["topic"] for r in out)), "midterm:", sum("midterm" in r["exams"] for r in out))
