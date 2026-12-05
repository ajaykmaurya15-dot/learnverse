import { useMemo } from "react";

const GLYPHS = ["{ }", "</>", "( )", "=>", ";", "[ ]", "SELECT", "void", "useState", "class", "λ", "&&", "JOIN", "++"];

/** Animated 3D space: stars, a moving neon grid floor and floating code symbols. */
export default function Background() {
  const floaters = useMemo(
    () =>
      Array.from({ length: 18 }, (_, i) => ({
        text: GLYPHS[i % GLYPHS.length],
        left: Math.random() * 100,
        delay: -Math.random() * 30,
        duration: 22 + Math.random() * 20,
        size: 0.8 + Math.random() * 1.4,
        depth: Math.round(Math.random() * 400 - 200),
      })),
    []
  );
  return (
    <div className="bg" aria-hidden="true">
      <div className="stars s1" />
      <div className="stars s2" />
      <div className="glow g1" />
      <div className="glow g2" />
      <div className="floor-wrap">
        <div className="floor" />
      </div>
      <div className="floaters">
        {floaters.map((f, i) => (
          <span
            key={i}
            className="floater"
            style={{
              left: f.left + "%",
              animationDelay: f.delay + "s",
              animationDuration: f.duration + "s",
              fontSize: f.size + "rem",
              "--z": f.depth + "px",
            }}
          >
            {f.text}
          </span>
        ))}
      </div>
    </div>
  );
}
