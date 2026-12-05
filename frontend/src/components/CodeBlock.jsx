import { useMemo, useState } from "react";

const KEYWORDS = {
  java: "abstract assert boolean break byte case catch char class const continue default do double else enum extends final finally float for if implements import instanceof int interface long native new package private protected public return short static super switch synchronized this throw throws try void volatile while var record sealed permits yield when true false null",
  sql: "select from where insert into values update set delete create table primary key foreign references int varchar default not null auto_increment and or order by group having limit join left right inner on as count avg max min sum index view start transaction commit rollback describe explain distinct in like between",
  jsx: "import from export default function return const let var if else for while new true false null undefined async await of class extends",
  bash: "cd npm npx git",
  python: "and as assert async await break class continue def del elif else except finally for from global if import in is lambda match case nonlocal not or pass raise return try while with yield type True False None self print len range",
  typescript: "abstract any as asserts async await boolean break case catch class const constructor continue declare default delete do else enum export extends false finally for from function get if implements import in infer instanceof interface is keyof let namespace never new null number object of private protected public readonly return satisfies set static string super switch symbol this throw true try type typeof undefined unique unknown using var void while yield",
};

const TOKEN = /(\/\/[^\n]*|--[^\n]*|#[^\n]*)|("(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|`[^`]*`)|(<\/?[A-Z][\w.]*|<\/?[a-z][\w-]*|\/?>)|(\b\d[\d_.]*\b)|(@\w+)|([A-Za-z_$][\w$]*)/g;

function highlight(code, lang) {
  const kw = new Set((KEYWORDS[lang] || KEYWORDS.java).split(" "));
  const caseless = lang === "sql";
  const commentOk = (c) =>
    (c.startsWith("//") && lang !== "sql" && lang !== "bash" && lang !== "python") ||
    (c.startsWith("--") && lang === "sql") ||
    (c.startsWith("#") && (lang === "bash" || lang === "python"));
  const out = [];
  let last = 0;
  let m;
  TOKEN.lastIndex = 0;
  while ((m = TOKEN.exec(code))) {
    const [text, comment, str, tag, num, anno, word] = m;
    let cls = null;
    if (comment) {
      if (!commentOk(comment)) {
        // not a comment in this language: only colour the first char run, rescan the rest
        TOKEN.lastIndex = m.index + 1;
        continue;
      }
      cls = "t-com";
    } else if (str) cls = "t-str";
    else if (tag) {
      const prev = code[m.index - 1];
      if (lang !== "jsx" || (tag === ">" && (prev === "=" || prev === "-" || prev === " "))) {
        TOKEN.lastIndex = m.index + 1;
        continue;
      }
      cls = "t-tag";
    }
    else if (num) cls = "t-num";
    else if (anno) cls = "t-anno";
    else if (word) {
      const w = caseless ? word.toLowerCase() : word;
      if (kw.has(w)) cls = "t-kw";
      else if (/^[A-Z]/.test(word) && !caseless) cls = "t-type";
      else if (code[m.index + word.length] === "(") cls = "t-fn";
    }
    if (m.index > last) out.push(code.slice(last, m.index));
    out.push(cls ? <span key={m.index} className={cls}>{text}</span> : text);
    last = m.index + text.length;
  }
  if (last < code.length) out.push(code.slice(last));
  return out;
}

const FILE = { java: "Main.java", sql: "query.sql", jsx: "App.jsx", bash: "terminal", python: "main.py", typescript: "main.ts" };

/** Editor window with line numbers, syntax colours and a copy button. */
export default function CodeBlock({ code, language, onRun, running }) {
  const [copied, setCopied] = useState(false);
  const html = useMemo(() => highlight(code, language), [code, language]);
  const lines = code.split("\n").length;
  const match = code.match(/public class (\w+)/);
  const file = language === "java" && match ? match[1] + ".java" : FILE[language] || "code";

  const copy = () => {
    navigator.clipboard?.writeText(code);
    setCopied(true);
    setTimeout(() => setCopied(false), 1200);
  };

  return (
    <div className="editor">
      <div className="editor-bar">
        <span className="dots"><i /><i /><i /></span>
        <span className="file">{file}</span>
        <button className="icon-btn" onClick={copy} title="Copy code">{copied ? "✓ Copied" : "⧉ Copy"}</button>
        <button className="run-btn" onClick={onRun} disabled={running}>
          {running ? "⏳ Running" : "▶ Run"}
        </button>
      </div>
      <div className="editor-body">
        <pre className="gutter">{Array.from({ length: lines }, (_, i) => i + 1).join("\n")}</pre>
        <pre className="code"><code>{html}</code></pre>
      </div>
    </div>
  );
}
