import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import java_book, db_book, react_book, python_book, ai_ml_book, typescript_book

LEVELS = ["basic", "advanced", "expert"]

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "backend", "src", "main", "resources", "books")
os.makedirs(out, exist_ok=True)
for mod in (java_book, db_book, react_book, python_book, ai_ml_book, typescript_book):
    b = mod.BOOK
    last = 0
    counts = {l: 0 for l in LEVELS}
    for i, p in enumerate(b["pages"]):
        p.setdefault("language", b["language"])
        p.pop("_run", None)
        where = (b["slug"], i, p["title"])
        assert len(p["code"]) < 4000, (*where, "code too long")
        assert len(p["output"]) < 3000, (*where, "output too long")
        assert len(p["concept"]) < 1000, (*where, "concept too long")
        assert len(" | ".join(p["flow"])) < 500, (*where, "flow too long")
        # level: basic (guests) / advanced (logged in) / expert (approved users)
        p.setdefault("level", "basic")
        assert p["level"] in LEVELS, (*where, "bad level", p["level"])
        rank = LEVELS.index(p["level"])
        assert rank >= last, (*where, "pages must go basic -> advanced -> expert")
        last = rank
        counts[p["level"]] += 1
        # refs: "learn more" links, [{"title": ..., "url": ...}]
        refs = p.get("refs") or []
        for r in refs:
            assert r.get("title") and str(r.get("url", "")).startswith("https://"), (*where, "bad ref", r)
        p["refs"] = refs[:4]
        assert len(json.dumps(p["refs"], ensure_ascii=False)) < 2000, (*where, "refs too long")
    with open(f"{out}/{b['slug']}.json", "w", encoding="utf-8") as f:
        json.dump(b, f, ensure_ascii=False, indent=2)
    print(f"{b['slug']:<10} {len(b['pages']):>3} pages  basic {counts['basic']:>2} | advanced {counts['advanced']:>2} | expert {counts['expert']:>2}")
