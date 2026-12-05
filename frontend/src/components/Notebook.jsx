import { useCallback, useEffect, useRef, useState } from "react";
import { api } from "../api.js";
import CodeBlock from "./CodeBlock.jsx";
import OutputPanel from "./OutputPanel.jsx";
import FlowVisual from "./FlowVisual.jsx";
import Confetti from "./Confetti.jsx";
import LockedPage, { levelInfo } from "./LockedPage.jsx";

const FLIP_MS = 700;

/** An open notebook: left page = concept + visual, right page = code + output. Pages flip in 3D. */
export default function Notebook({ slug, saved, me, plan, onClose, onProgress, onSignIn, onAccessChanged }) {
  const [book, setBook] = useState(null);
  const [error, setError] = useState("");
  const [page, setPage] = useState(saved?.currentPage || 0);
  const [done, setDone] = useState(() => new Set(saved?.completedPages || []));
  const [flip, setFlip] = useState(null); // "next" | "prev" | null
  const [runId, setRunId] = useState(0);
  const [running, setRunning] = useState(false);
  const [tocOpen, setTocOpen] = useState(false);
  const [toast, setToast] = useState(saved && saved.currentPage > 0 ? `📍 Resumed at page ${saved.currentPage + 1}` : "");
  const [saveState, setSaveState] = useState("saved");
  const [celebrate, setCelebrate] = useState(false);
  const wasComplete = useRef(null);

  // Load the book (again, in place, if the visitor's plan changes, e.g. Expert approved)
  useEffect(() => {
    api.getBook(slug).then(setBook).catch((e) => setError(e.message));
  }, [slug, plan]);

  // Hide the toast after a moment
  useEffect(() => {
    if (!toast) return;
    const t = setTimeout(() => setToast(""), 2600);
    return () => clearTimeout(t);
  }, [toast]);

  // Save checkpoint (debounced) whenever the page or completed set changes
  useEffect(() => {
    if (!book) return;
    setSaveState("saving");
    const t = setTimeout(() => {
      api
        .saveProgress(slug, page, [...done], book.pages.length)
        .then((p) => {
          onProgress(p);
          setSaveState("saved");
        })
        .catch(() => setSaveState("error"));
    }, 500);
    return () => clearTimeout(t);
  }, [book, page, done, slug, onProgress]);

  // Celebrate when the last concept gets completed
  useEffect(() => {
    if (!book) return;
    const complete = done.size >= book.pages.length;
    if (wasComplete.current === false && complete) setCelebrate(true);
    wasComplete.current = complete;
  }, [done, book]);

  // On phones the pages are stacked, so jump to the top of the new page after a flip
  const firstPage = useRef(true);
  useEffect(() => {
    if (firstPage.current) {
      firstPage.current = false;
      return;
    }
    if (window.innerWidth <= 960) {
      document.querySelector(".book-open")?.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }, [page]);

  const markDone = useCallback((i) => {
    setDone((prev) => (prev.has(i) ? prev : new Set(prev).add(i)));
  }, []);

  const goTo = useCallback(
    (target) => {
      if (!book || flip || target === page || target < 0 || target >= book.pages.length) return;
      const dir = target > page ? "next" : "prev";
      if (dir === "next" && !book.pages[page]?.locked) markDone(page); // moving on = you've seen it
      setFlip(dir);
      setTocOpen(false);
      setTimeout(() => {
        setPage(target);
        setRunId(0);
        setRunning(false);
      }, FLIP_MS / 2);
      setTimeout(() => setFlip(null), FLIP_MS);
    },
    [book, flip, page, markDone]
  );

  // Keyboard: ← → to flip, Esc to close
  useEffect(() => {
    const onKey = (e) => {
      if (e.target.tagName === "INPUT") return;
      if (e.key === "ArrowRight") goTo(page + 1);
      else if (e.key === "ArrowLeft") goTo(page - 1);
      else if (e.key === "Escape") (tocOpen ? setTocOpen(false) : onClose());
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [goTo, page, tocOpen, onClose]);

  // Swipe on touch screens
  const touchX = useRef(null);
  const onTouchStart = (e) => (touchX.current = e.touches[0].clientX);
  const onTouchEnd = (e) => {
    if (touchX.current == null) return;
    const dx = e.changedTouches[0].clientX - touchX.current;
    if (Math.abs(dx) > 60) goTo(dx < 0 ? page + 1 : page - 1);
    touchX.current = null;
  };

  if (error) {
    return (
      <div className="nb-loading">
        ⚠️ {error} <button className="btn" onClick={onClose}>Back to shelf</button>
      </div>
    );
  }
  if (!book) return <div className="nb-loading"><div className="spinner" /> Opening notebook…</div>;

  const p = book.pages[Math.min(page, book.pages.length - 1)];
  const total = book.pages.length;
  const isLast = page === total - 1;
  const percent = Math.round((done.size * 100) / total);

  return (
    <div className="nb-stage" style={{ "--c": book.color, "--a": book.accent }}>
      <div className="nb-toolbar">
        <button className="btn ghost" onClick={onClose}>← Shelf</button>
        <div className="nb-title">
          <span className="nb-icon">{book.icon}</span>
          <div>
            <b>{book.title}</b>
            <div className="nb-progress">
              <div className="nb-progress-bar"><div style={{ width: percent + "%" }} /></div>
              <span>{done.size}/{total} done · {percent}%</span>
            </div>
          </div>
        </div>
        <span className={`save-state ${saveState}`}>
          {saveState === "error" ? "⚠ Not saved" : "☁ Progress saved"}
        </span>
        <button className="btn ghost" onClick={() => setTocOpen((v) => !v)}>☰ Contents</button>
      </div>

      <LevelLegend pages={book.pages} />

      <div className="book-wrap" onTouchStart={onTouchStart} onTouchEnd={onTouchEnd}>
        <button className="nav-arrow left" onClick={() => goTo(page - 1)} disabled={page === 0} aria-label="Previous page">‹</button>

        <div className={`book-open ${flip ? "turning" : ""}`}>
          <div className="spine-shadow" />

          {/* LEFT PAGE: the idea */}
          <section className="leaf left">
            <div className="leaf-head">
              <span className="chip">{p.version}</span>
              <span className="page-no">Page {page + 1} / {total}</span>
            </div>
            <LevelBadge level={p.level} locked={p.locked} />
            <h2 className="concept-title">
              {done.has(page) && <span className="done-badge" title="Completed">✓</span>}
              {p.title}
            </h2>
            {p.locked ? (
              <p className="concept locked-concept">{levelInfo(p.level).teaser}</p>
            ) : (
              <>
                <p className="concept">{p.concept}</p>
                <div className="visual-label">👁 How it works</div>
                <FlowVisual key={page} steps={p.flow} color={book.color} />
                {p.refs?.length > 0 && (
                  <div className="refs">
                    <div className="visual-label">📚 Learn more</div>
                    <ul>
                      {p.refs.map((r, i) => (
                        <li key={i}>
                          <a href={r.url} target="_blank" rel="noopener noreferrer">{r.title} ↗</a>
                        </li>
                      ))}
                    </ul>
                  </div>
                )}
              </>
            )}
            <div className="leaf-foot">
              <span>{book.icon} {book.title}</span>
              <span>{page * 2 + 1}</span>
            </div>
          </section>

          {/* RIGHT PAGE: code + output */}
          <section className="leaf right">
            {p.locked ? (
              <LockedPage level={p.level} plan={plan} me={me} onSignIn={onSignIn} onAccessChanged={onAccessChanged} />
            ) : (
            <>
            <CodeBlock
              code={p.code}
              language={p.language}
              running={running}
              onRun={() => {
                setRunning(true);
                setRunId((r) => r + 1);
              }}
            />
            <div className="output-label">
              {p.outputType === "browser" ? "🖥 What you see in the browser" : "⌨ Output"}
            </div>
            <OutputPanel
              key={page}
              output={p.output}
              type={p.outputType}
              language={p.language}
              runId={runId}
              instant={done.has(page)}
              onDone={() => {
                setRunning(false);
                markDone(page);
              }}
            />
            </>
            )}
            <div className="leaf-foot">
              <span>← → keys or swipe to flip</span>
              <span>{page * 2 + 2}</span>
            </div>
          </section>

          {flip && (
            <div className={`flipper ${flip}`}>
              <div className="flip-face front" />
              <div className="flip-face back" />
            </div>
          )}
        </div>

        {isLast ? (
          <button
            className="nav-arrow right finish"
            onClick={() => {
              if (!p.locked) markDone(page);
              if (done.has(page) && done.size >= total) setCelebrate(true);
            }}
            aria-label="Finish book"
          >
            ✓
          </button>
        ) : (
          <button className="nav-arrow right" onClick={() => goTo(page + 1)} aria-label="Next page">›</button>
        )}
      </div>

      <div className="page-dots">
        {book.pages.map((pg, i) => (
          <button
            key={i}
            className={`dot ${i === page ? "on" : ""} ${done.has(i) ? "done" : ""} ${pg.locked ? "locked" : ""}`}
            onClick={() => goTo(i)}
            title={`${i + 1}. ${pg.title}`}
          />
        ))}
      </div>

      {tocOpen && (
        <aside className="toc">
          <div className="toc-head">
            <b>{book.icon} Contents</b>
            <button className="icon-btn" onClick={() => setTocOpen(false)}>✕</button>
          </div>
          <ol>
            {book.pages.map((pg, i) => (
              <li key={i} className={i === page ? "on" : ""} onClick={() => { setTocOpen(false); goTo(i); }}>
                <span className="toc-check">{done.has(i) ? "✅" : i === page ? "📍" : pg.locked ? "🔒" : "○"}</span>
                <span className={`toc-title ${pg.locked ? "toc-locked" : ""}`}>{pg.title}</span>
                <span className={`toc-level lv-${pg.level}`}>{levelInfo(pg.level).icon}</span>
                <span className="toc-ver">{pg.version}</span>
              </li>
            ))}
          </ol>
        </aside>
      )}

      {toast && <div className="toast">{toast}</div>}
      {celebrate && <Confetti title={book.title} onClose={() => setCelebrate(false)} />}
    </div>
  );
}

function LevelBadge({ level, locked }) {
  const info = levelInfo(level);
  return (
    <div className={`level-badge lv-${level}`}>
      {info.icon} {info.label}{locked ? " · 🔒 locked" : ""}
    </div>
  );
}

/** 🟢 Basic 12 · 🔵 Advanced 14 🔒 · 💎 Expert 8 🔒 */
function LevelLegend({ pages }) {
  const levels = ["basic", "advanced", "expert"];
  return (
    <div className="level-legend">
      {levels.map((l) => {
        const list = pages.filter((p) => p.level === l);
        if (list.length === 0) return null;
        const locked = list.some((p) => p.locked);
        return (
          <span key={l} className={`legend-item lv-${l} ${locked ? "is-locked" : ""}`}>
            {levelInfo(l).icon} {levelInfo(l).label} <b>{list.length}</b> {locked ? "🔒" : "✓"}
          </span>
        );
      })}
    </div>
  );
}
