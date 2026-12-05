P = []
def page(title, version, concept, flow, code, output, out_type="browser", language="jsx"):
    P.append(dict(title=title, version=version, concept=concept, flow=flow,
                  code=code.strip("\n"), output=output.strip("\n"), outputType=out_type, language=language))

page("Create a React App", "Setup",
 "Vite creates a React project in seconds. npm run dev starts a live-reloading dev server.",
 ["npm create vite", "npm install", "npm run dev", "browser"],
 """
npm create vite@latest my-app -- --template react
cd my-app
npm install
npm run dev
""", """
  VITE v6.0.0  ready in 312 ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
""", out_type="terminal", language="bash")

page("JSX", "Core",
 "JSX looks like HTML inside JavaScript. Curly braces {} drop in any JS expression.",
 ["JSX", "compiled", "React.createElement", "DOM"],
 """
function App() {
  const name = "Ajay";
  const year = 2026;
  return (
    <div>
      <h1>Hello, {name}! 👋</h1>
      <p>Welcome to React in {year}</p>
      <p>2 + 3 = {2 + 3}</p>
    </div>
  );
}
""", """
# Hello, Ajay! 👋
Welcome to React in 2026
2 + 3 = 5
""")

page("Components", "Core",
 "Components are reusable UI building blocks — just functions that return JSX.",
 ["<App>", "<Header>", "<Card>", "<Card>"],
 """
function Header() {
  return <h2>📚 LearnVerse</h2>;
}

function Card() {
  return <div className="card">I am a card</div>;
}

export default function App() {
  return (
    <>
      <Header />
      <Card />
      <Card />
    </>
  );
}
""", """
## 📚 LearnVerse
[ I am a card ]
[ I am a card ]
""")

page("Props", "Core",
 "Props pass data from parent to child, like function arguments.",
 ["Parent", "props ↓", "Child renders"],
 """
function Badge({ lang, level }) {
  return <span className="badge">{lang} · {level}</span>;
}

export default function App() {
  return (
    <div>
      <Badge lang="Java" level="Pro" />
      <Badge lang="SQL" level="Intermediate" />
      <Badge lang="React" level="Beginner" />
    </div>
  );
}
""", """
[Java · Pro]  [SQL · Intermediate]  [React · Beginner]
""")

page("State with useState", "Hooks",
 "State is a component's memory. When state changes, React re-renders the UI.",
 ["click", "setCount()", "re-render", "new UI"],
 """
import { useState } from "react";

export default function Counter() {
  const [count, setCount] = useState(0);
  return (
    <div>
      <h2>Count: {count}</h2>
      <button onClick={() => setCount(count + 1)}>+1</button>
      <button onClick={() => setCount(0)}>Reset</button>
    </div>
  );
}
""", """
## Count: 0
[ +1 ]  [ Reset ]

▶ clicked +1 three times
## Count: 3
""")

page("Handling Events", "Core",
 "Pass a function to onClick, onChange, onSubmit... React calls it when the event happens.",
 ["user action", "event handler", "update state"],
 """
import { useState } from "react";

export default function Mood() {
  const [mood, setMood] = useState("😐");
  return (
    <div>
      <h1>{mood}</h1>
      <button onClick={() => setMood("😄")}>Happy</button>
      <button onClick={() => setMood("😴")}>Sleepy</button>
      <button onDoubleClick={() => setMood("🤯")}>Double-click me</button>
    </div>
  );
}
""", """
# 😐
[ Happy ] [ Sleepy ] [ Double-click me ]

▶ clicked Happy
# 😄
""")

page("Conditional Rendering", "Patterns",
 "Show different UI based on a condition with ? : or &&.",
 ["isLoggedIn?", "true → Dashboard", "false → Login"],
 """
import { useState } from "react";

export default function Gate() {
  const [loggedIn, setLoggedIn] = useState(false);
  return (
    <div>
      {loggedIn ? <h2>Welcome back 🎉</h2> : <h2>Please log in 🔒</h2>}
      {loggedIn && <p>You have 3 new lessons</p>}
      <button onClick={() => setLoggedIn(!loggedIn)}>
        {loggedIn ? "Logout" : "Login"}
      </button>
    </div>
  );
}
""", """
## Please log in 🔒
[ Login ]

▶ clicked Login
## Welcome back 🎉
You have 3 new lessons
[ Logout ]
""")

page("Lists & Keys", "Patterns",
 "Turn an array into UI with map(). Give each item a stable key so React can track it.",
 ["array", ".map()", "<li key>", "list UI"],
 """
const books = [
  { id: 1, title: "Java", icon: "☕" },
  { id: 2, title: "Database", icon: "🗄️" },
  { id: 3, title: "React", icon: "⚛️" },
];

export default function Shelf() {
  return (
    <ul>
      {books.map(b => (
        <li key={b.id}>{b.icon} {b.title}</li>
      ))}
    </ul>
  );
}
""", """
• ☕ Java
• 🗄️ Database
• ⚛️ React
""")

page("Forms (Controlled Inputs)", "Patterns",
 "The input's value lives in state; every keystroke updates it. React is the single source of truth.",
 ["type", "onChange", "setState", "value shows"],
 """
import { useState } from "react";

export default function Signup() {
  const [name, setName] = useState("");
  const [done, setDone] = useState(false);
  return (
    <form onSubmit={e => { e.preventDefault(); setDone(true); }}>
      <input value={name} onChange={e => setName(e.target.value)}
             placeholder="Your name" />
      <button>Join</button>
      <p>Preview: {name.toUpperCase()}</p>
      {done && <p>✅ Welcome, {name}!</p>}
    </form>
  );
}
""", """
[ Your name        ] [ Join ]
▶ typed "ajay"
Preview: AJAY
▶ clicked Join
✅ Welcome, ajay!
""")

page("useEffect", "Hooks",
 "useEffect runs side effects after render: timers, API calls, subscriptions. Return a cleanup function.",
 ["render", "effect runs", "cleanup on unmount"],
 """
import { useState, useEffect } from "react";

export default function Timer() {
  const [seconds, setSeconds] = useState(0);
  useEffect(() => {
    const id = setInterval(() => setSeconds(s => s + 1), 1000);
    return () => clearInterval(id);   // cleanup
  }, []);                              // [] = run once
  return <h2>⏱ {seconds}s on this page</h2>;
}
""", """
## ⏱ 0s on this page
▶ after 5 seconds
## ⏱ 5s on this page
""")

page("Fetching Data from an API", "Hooks",
 "Call your backend in useEffect, store the result in state, render it. This app loads its books this way from the Java backend.",
 ["React", "fetch /api/books", "Java backend", "DB", "JSON → UI"],
 """
import { useState, useEffect } from "react";

export default function Books() {
  const [books, setBooks] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch("/api/books")
      .then(res => res.json())
      .then(data => { setBooks(data); setLoading(false); });
  }, []);

  if (loading) return <p>Loading… ⏳</p>;
  return books.map(b => <p key={b.slug}>{b.icon} {b.title} — {b.pageCount} pages</p>);
}
""", """
Loading… ⏳
▶ response arrived
☕ Java Notebook — 30 pages
🗄️ Database Notebook — 18 pages
⚛️ React Notebook — 16 pages
""")

page("useRef", "Hooks",
 "useRef holds a value that survives re-renders without causing one — often used to grab a DOM element.",
 ["ref = useRef()", "<input ref>", "ref.current.focus()"],
 """
import { useRef } from "react";

export default function Focus() {
  const inputRef = useRef(null);
  return (
    <div>
      <input ref={inputRef} placeholder="Click the button →" />
      <button onClick={() => inputRef.current.focus()}>Focus input</button>
    </div>
  );
}
""", """
[ Click the button → ] [ Focus input ]
▶ clicked Focus input
[ |                  ]  ← cursor is now blinking here
""")

page("Context — Global Data", "Hooks",
 "Context shares data (theme, logged-in user) with any component, without passing props through every level.",
 ["Provider (top)", "…many levels…", "useContext (deep)"],
 """
import { createContext, useContext } from "react";

const ThemeContext = createContext("light");

function Button() {
  const theme = useContext(ThemeContext);
  return <button className={theme}>I am {theme} 🎨</button>;
}

export default function App() {
  return (
    <ThemeContext.Provider value="dark">
      <Button />
    </ThemeContext.Provider>
  );
}
""", """
[ I am dark 🎨 ]
""")

page("Custom Hooks", "Patterns",
 "Extract reusable stateful logic into your own useSomething function.",
 ["logic", "useToggle()", "reuse anywhere"],
 """
import { useState } from "react";

function useToggle(initial = false) {
  const [on, setOn] = useState(initial);
  const toggle = () => setOn(v => !v);
  return [on, toggle];
}

export default function Lamp() {
  const [on, toggle] = useToggle();
  return (
    <div>
      <h1>{on ? "💡" : "🌑"}</h1>
      <button onClick={toggle}>Switch</button>
    </div>
  );
}
""", """
# 🌑
[ Switch ]
▶ clicked Switch
# 💡
""")

page("useMemo & Performance", "Hooks",
 "useMemo remembers an expensive result and recalculates only when its inputs change.",
 ["input changes?", "no → cached", "yes → recompute"],
 """
import { useState, useMemo } from "react";

export default function Primes() {
  const [limit, setLimit] = useState(30);
  const [dark, setDark] = useState(false);

  const primes = useMemo(() => {
    const out = [];
    for (let n = 2; n <= limit; n++)
      if (out.every(p => n % p !== 0)) out.push(n);
    return out;
  }, [limit]);           // theme toggle won't recompute

  return (
    <div className={dark ? "dark" : ""}>
      <p>{primes.length} primes ≤ {limit}: {primes.join(", ")}</p>
      <button onClick={() => setDark(!dark)}>Toggle theme</button>
    </div>
  );
}
""", """
10 primes ≤ 30: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29
[ Toggle theme ]
▶ toggled theme — primes NOT recalculated ⚡
""")

page("Actions & useActionState", "React 19 (2024)",
 "React 19 forms can take an async action directly; useActionState tracks its result and pending state.",
 ["submit", "async action", "isPending", "new state"],
 """
import { useActionState } from "react";

async function subscribe(prev, formData) {
  await new Promise(r => setTimeout(r, 800));   // fake API
  return "🎉 Subscribed: " + formData.get("email");
}

export default function Newsletter() {
  const [message, formAction, isPending] = useActionState(subscribe, "");
  return (
    <form action={formAction}>
      <input name="email" placeholder="you@mail.com" />
      <button disabled={isPending}>
        {isPending ? "Sending…" : "Subscribe"}
      </button>
      <p>{message}</p>
    </form>
  );
}
""", """
[ you@mail.com ] [ Subscribe ]
▶ submitted ajay@mail.com
[ Sending… ]
🎉 Subscribed: ajay@mail.com

You finished the React notebook! 🎓
""")

BOOK = dict(slug="react", title="React Notebook", subtitle="Components, hooks & React 19",
            color="#61dafb", accent="#20232a", icon="⚛️", language="jsx", sortOrder=3, pages=P)
