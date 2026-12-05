import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import java_book, db_book, react_book, python_book, ai_ml_book, typescript_book

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "backend", "src", "main", "resources", "books")
os.makedirs(out, exist_ok=True)
for mod in (java_book, db_book, react_book, python_book, ai_ml_book, typescript_book):
    b = mod.BOOK
    for i, p in enumerate(b["pages"]):
        p.setdefault("language", b["language"])
        p.pop("_run", None)
        assert len(p["code"]) < 4000, (b["slug"], i, "code")
        assert len(p["output"]) < 3000, (b["slug"], i, "output")
        assert len(p["concept"]) < 1000, (b["slug"], i, "concept")
        assert len(" | ".join(p["flow"])) < 500
    with open(f"{out}/{b['slug']}.json", "w", encoding="utf-8") as f:
        json.dump(b, f, ensure_ascii=False, indent=2)
    print(b["slug"], len(b["pages"]), "pages")
