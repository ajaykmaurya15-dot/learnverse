import { useMemo } from "react";

const BITS = ["🎉", "⭐", "✨", "🎓", "💡", "🚀", "🏆"];

export default function Confetti({ title, onClose }) {
  const pieces = useMemo(
    () => Array.from({ length: 40 }, () => ({
      e: BITS[Math.floor(Math.random() * BITS.length)],
      x: Math.random() * 100,
      d: Math.random() * 0.8,
      r: Math.random() * 720 - 360,
      s: 1 + Math.random() * 1.5,
    })),
    []
  );
  return (
    <div className="celebrate" onClick={onClose}>
      {pieces.map((p, i) => (
        <span key={i} className="confetti" style={{ left: p.x + "%", animationDelay: p.d + "s", "--r": p.r + "deg", fontSize: p.s + "rem" }}>{p.e}</span>
      ))}
      <div className="celebrate-card">
        <div className="trophy">🏆</div>
        <h2>Notebook complete!</h2>
        <p>You mastered every concept in <b>{title}</b>.</p>
        <button className="btn primary">Awesome →</button>
      </div>
    </div>
  );
}
