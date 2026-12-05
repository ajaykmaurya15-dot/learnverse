import { useEffect, useState } from "react";

const RUN_LINE = {
  java: "Compiling & running on the JVM…",
  sql: "Executing query…",
  jsx: "Vite: hot reloading…",
  bash: "Running commands…",
  python: "Running with Python 3…",
  typescript: "tsc: type checking, then node…",
};

/**
 * Shows the result of the code: a terminal (Java/SQL) or a mini browser (React).
 * runId changes every time Run is pressed; the output then "types" itself line by line.
 */
export default function OutputPanel({ output, type, language, runId, instant, onDone }) {
  const lines = output.split("\n");
  const [shown, setShown] = useState(instant ? lines.length : 0);
  const [phase, setPhase] = useState(instant ? "done" : "idle");

  useEffect(() => {
    if (runId === 0) {
      setShown(instant ? lines.length : 0);
      setPhase(instant ? "done" : "idle");
      return;
    }
    setShown(0);
    setPhase("compiling");
    let i = 0;
    let timer;
    const start = setTimeout(() => {
      setPhase("printing");
      timer = setInterval(() => {
        i += 1;
        setShown(i);
        if (i >= lines.length) {
          clearInterval(timer);
          setPhase("done");
          onDone?.();
        }
      }, 90);
    }, 650);
    return () => {
      clearTimeout(start);
      clearInterval(timer);
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [runId, output]);

  const visible = lines.slice(0, shown);

  if (type === "browser") {
    return (
      <div className="browser">
        <div className="browser-bar">
          <span className="dots"><i /><i /><i /></span>
          <span className="url">🔒 localhost:5173</span>
        </div>
        <div className="browser-body">
          {phase === "idle" && <Hint />}
          {phase === "compiling" && <div className="compiling">⚡ {RUN_LINE.jsx}</div>}
          {visible.map((l, i) => <BrowserLine key={i} line={l} />)}
        </div>
      </div>
    );
  }

  return (
    <div className="terminal">
      <div className="terminal-bar">
        <span>⌨ Terminal</span>
        <span className={`status ${phase}`}>{phase === "done" ? "● exit 0" : phase === "idle" ? "○ ready" : "◌ running"}</span>
      </div>
      <pre className="terminal-body">
        {phase === "idle" && <Hint />}
        {phase === "compiling" && <span className="t-dim">{RUN_LINE[language] || "Running…"}<span className="cursor">▋</span>{"\n"}</span>}
        {visible.map((l, i) => <TermLine key={i} line={l} />)}
        {phase === "printing" && <span className="cursor">▋</span>}
      </pre>
    </div>
  );
}

function Hint() {
  return <span className="hint">Press <b>▶ Run</b> to execute this code</span>;
}

function TermLine({ line }) {
  const m = line.match(/^(\$ |mysql> |jshell> |>>> )(.*)$/);
  if (m) return <span><span className="t-prompt">{m[1]}</span><span className="t-cmd">{m[2]}</span>{"\n"}</span>;
  if (/^[+|]/.test(line)) return <span className="t-table">{line + "\n"}</span>;
  if (/^(Query OK|Records:|\d+ rows? in set)/.test(line)) return <span className="t-dim">{line + "\n"}</span>;
  if (line.startsWith("--")) return <span className="t-dim">{line + "\n"}</span>;
  return <span>{line + "\n"}</span>;
}

function BrowserLine({ line }) {
  if (!line.trim()) return <div className="b-gap" />;
  if (line.startsWith("▶ ")) return <div className="b-event">{line}</div>;
  if (line.startsWith("## ")) return <h3 className="b-h2">{withButtons(line.slice(3))}</h3>;
  if (line.startsWith("# ")) return <h2 className="b-h1">{withButtons(line.slice(2))}</h2>;
  if (line.startsWith("• ")) return <div className="b-li">{line}</div>;
  return <div className="b-p">{withButtons(line)}</div>;
}

// "[ Login ]" → looks like a button
function withButtons(text) {
  return text.split(/(\[[^\]]+\])/g).map((part, i) =>
    part.startsWith("[") ? <span key={i} className="b-btn">{part.slice(1, -1).trim()}</span> : part
  );
}
