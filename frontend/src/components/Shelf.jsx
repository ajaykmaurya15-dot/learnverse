import { useState } from "react";

/** The 3D library: notebooks standing on a glowing shelf. The scene tilts with your mouse. */
export default function Shelf({ books, progress, onOpen, username, plan }) {
  const [opening, setOpening] = useState(null);

  const open = (slug) => {
    setOpening(slug);
    setTimeout(() => onOpen(slug), 350); // short open animation
  };

  const totalDone = Object.values(progress).reduce((s, p) => s + (p.completedPages?.length || 0), 0);
  const totalPages = books.reduce((s, b) => s + b.pageCount, 0);

  return (
    <main className="shelf-page">
      <section className="shelf-intro">
        <h1>{username ? `Welcome back, ${username}` : "Your coding library"} ✨</h1>
        <p>Pick a notebook. It opens right where you stopped.</p>
        <div className="plan-explainer">
          <span className={plan === "guest" ? "on" : ""}>🟢 Basic: free for everyone</span>
          <span className={plan === "member" ? "on" : ""}>🔵 Advanced: free account</span>
          <span className={plan === "expert" ? "on" : ""}>💎 Expert: on approval</span>
        </div>
        {totalPages > 0 && (
          <div className="xp">
            <div className="xp-bar"><div style={{ width: `${(totalDone / totalPages) * 100}%` }} /></div>
            <span>⭐ {totalDone * 10} XP · {totalDone}/{totalPages} concepts mastered</span>
          </div>
        )}
      </section>

      <div className="scene">
        <div className="shelf-3d">
          <div className="books-row">
            {books.map((b, i) => (
              <Book3D
                key={b.slug}
                book={b}
                index={i}
                prog={progress[b.slug]}
                opening={opening === b.slug}
                dim={opening && opening !== b.slug}
                onClick={() => open(b.slug)}
              />
            ))}
            {books.length === 0 && <div className="loading-books">Loading notebooks… ⏳</div>}
          </div>
          <div className="plank">
            <div className="plank-top" />
            <div className="plank-front" />
          </div>
        </div>
      </div>
    </main>
  );
}

function Book3D({ book, index, prog, opening, dim, onClick }) {
  const percent = prog?.percent || 0;
  const page = prog ? prog.currentPage + 1 : 1;
  const style = {
    "--c": book.color,
    "--a": book.accent,
    "--delay": `${index * 0.15}s`,
  };
  return (
    <button
      className={`book3d ${opening ? "opening" : ""} ${dim ? "dim" : ""}`}
      style={style}
      onClick={onClick}
      aria-label={`Open ${book.title}`}
    >
      <div className="book3d-inner">
        <div className="face cover">
          <div className="cover-shine" />
          <div className="cover-icon">{book.icon}</div>
          <div className="cover-title">{book.title}</div>
          <div className="cover-sub">{book.subtitle}</div>
          {(book.basicCount > 0 || book.advancedCount > 0 || book.expertCount > 0) && (
            <div className="cover-levels">
              <span title="Basic">🟢 {book.basicCount}</span>
              <span title="Advanced">🔵 {book.advancedCount}</span>
              <span title="Expert">💎 {book.expertCount}</span>
            </div>
          )}
          <div className="cover-foot">
            <Ring percent={percent} />
            <div className="cover-meta">
              <b>{book.pageCount} pages</b>
              <span>{prog ? `Continue p.${page} →` : "Start reading →"}</span>
            </div>
          </div>
        </div>
        <div className="face spine"><span>{book.icon} {book.title}</span></div>
        <div className="face paper-right" />
        <div className="face paper-top" />
        <div className="face back" />
      </div>
      <div className="book-shadow" />
    </button>
  );
}

function Ring({ percent }) {
  const r = 18;
  const c = 2 * Math.PI * r;
  return (
    <svg className="ring" viewBox="0 0 44 44" width="44" height="44">
      <circle cx="22" cy="22" r={r} className="ring-bg" />
      <circle cx="22" cy="22" r={r} className="ring-fg" strokeDasharray={c} strokeDashoffset={c - (c * percent) / 100} />
      <text x="22" y="26" textAnchor="middle">{percent}%</text>
    </svg>
  );
}
