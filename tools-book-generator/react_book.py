P = []
def page(title, version, concept, flow, code, output, out_type="browser", language="jsx",
         level=None, refs=None):
    P.append(dict(title=title, version=version, concept=concept, flow=flow,
                  code=code.strip("\n"), output=output.strip("\n"), outputType=out_type, language=language,
                  level=level, refs=refs or []))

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
""", out_type="terminal", language="bash", level="basic",
 refs=[dict(title="react.dev: Creating a React App", url="https://react.dev/learn/creating-a-react-app"),
       dict(title="Vite: Getting Started", url="https://vite.dev/guide/")])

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
""", level="basic",
 refs=[dict(title="react.dev: Writing Markup with JSX", url="https://react.dev/learn/writing-markup-with-jsx"),
       dict(title="react.dev: JavaScript in JSX with Curly Braces", url="https://react.dev/learn/javascript-in-jsx-with-curly-braces")])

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
""", level="basic",
 refs=[dict(title="react.dev: Your First Component", url="https://react.dev/learn/your-first-component"),
       dict(title="react.dev: Importing and Exporting Components", url="https://react.dev/learn/importing-and-exporting-components")])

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
""", level="basic",
 refs=[dict(title="react.dev: Passing Props to a Component", url="https://react.dev/learn/passing-props-to-a-component")])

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
""", level="basic",
 refs=[dict(title="react.dev: State, a Component's Memory", url="https://react.dev/learn/state-a-components-memory"),
       dict(title="React reference: useState", url="https://react.dev/reference/react/useState")])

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
      <button onDoubleClick={() => setMood("🤯")}>
        Double-click me
      </button>
    </div>
  );
}
""", """
# 😐
[ Happy ] [ Sleepy ] [ Double-click me ]

▶ clicked Happy
# 😄
""", level="basic",
 refs=[dict(title="react.dev: Responding to Events", url="https://react.dev/learn/responding-to-events")])

page("Conditional Rendering", "Patterns",
 "Show different UI based on a condition with ? : or &&.",
 ["isLoggedIn?", "true → Dashboard", "false → Login"],
 """
import { useState } from "react";

export default function Gate() {
  const [loggedIn, setLoggedIn] = useState(false);
  return (
    <div>
      {loggedIn
        ? <h2>Welcome back 🎉</h2>
        : <h2>Please log in 🔒</h2>}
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
""", level="basic",
 refs=[dict(title="react.dev: Conditional Rendering", url="https://react.dev/learn/conditional-rendering")])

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
""", level="basic",
 refs=[dict(title="react.dev: Rendering Lists", url="https://react.dev/learn/rendering-lists")])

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
""", level="advanced",
 refs=[dict(title="react.dev: Reacting to Input with State", url="https://react.dev/learn/reacting-to-input-with-state"),
       dict(title="React DOM reference: <input>", url="https://react.dev/reference/react-dom/components/input")])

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
""", level="advanced",
 refs=[dict(title="react.dev: Synchronizing with Effects", url="https://react.dev/learn/synchronizing-with-effects"),
       dict(title="React reference: useEffect", url="https://react.dev/reference/react/useEffect")])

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
  return books.map(b => (
    <p key={b.slug}>
      {b.icon} {b.title} — {b.pageCount} pages
    </p>
  ));
}
""", """
Loading… ⏳
▶ response arrived
☕ Java Notebook — 30 pages
🗄️ Database Notebook — 23 pages
⚛️ React Notebook — 21 pages
""", level="advanced",
 refs=[dict(title="react.dev: You Might Not Need an Effect", url="https://react.dev/learn/you-might-not-need-an-effect"),
       dict(title="React reference: useEffect", url="https://react.dev/reference/react/useEffect")])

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
      <button onClick={() => inputRef.current.focus()}>
        Focus input
      </button>
    </div>
  );
}
""", """
[ Click the button → ] [ Focus input ]
▶ clicked Focus input
[ |                  ]  ← cursor is now blinking here
""", level="advanced",
 refs=[dict(title="react.dev: Manipulating the DOM with Refs", url="https://react.dev/learn/manipulating-the-dom-with-refs"),
       dict(title="React reference: useRef", url="https://react.dev/reference/react/useRef")])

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
""", level="advanced",
 refs=[dict(title="react.dev: Passing Data Deeply with Context", url="https://react.dev/learn/passing-data-deeply-with-context"),
       dict(title="React reference: useContext", url="https://react.dev/reference/react/useContext")])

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
""", level="advanced",
 refs=[dict(title="react.dev: Reusing Logic with Custom Hooks", url="https://react.dev/learn/reusing-logic-with-custom-hooks")])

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
""", level="advanced",
 refs=[dict(title="react.dev: Keeping Components Pure", url="https://react.dev/learn/keeping-components-pure"),
       dict(title="React reference: useMemo", url="https://react.dev/reference/react/useMemo")])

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
  const [message, formAction, isPending] =
    useActionState(subscribe, "");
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
""", level="advanced",
 refs=[dict(title="React DOM reference: <form>", url="https://react.dev/reference/react-dom/components/form"),
       dict(title="React reference: useActionState", url="https://react.dev/reference/react/useActionState")])


# ---------------- EXPERT ----------------

page("useReducer", "Hooks",
 "When many buttons change the same state in different ways, move the rules into one reducer function. Components only dispatch actions like { type: \"add\" }; the reducer takes the old state plus the action and returns the next state.",
 ["click", "dispatch(action)", "reducer(state, action)", "new state", "re-render"],
 """
import { useReducer } from "react";

function cartReducer(cart, action) {
  switch (action.type) {
    case "add": {
      const n = cart[action.book] ?? 0;
      return { ...cart, [action.book]: n + 1 };
    }
    case "clear":
      return {};
    default:
      throw new Error("Unknown action " + action.type);
  }
}

export default function Cart() {
  const [cart, dispatch] = useReducer(cartReducer, {});
  const add = book => dispatch({ type: "add", book });
  const items = Object.entries(cart);
  const total = items.reduce((sum, [, n]) => sum + n, 0);
  return (
    <div>
      <h2>🛒 {total} items</h2>
      <button onClick={() => add("Java")}>+ Java</button>
      <button onClick={() => add("SQL")}>+ SQL</button>
      <button onClick={() => dispatch({ type: "clear" })}>
        Clear
      </button>
      <ul>
        {items.map(([book, n]) => (
          <li key={book}>{book} × {n}</li>
        ))}
      </ul>
    </div>
  );
}
""", """
## 🛒 0 items
[ + Java ] [ + SQL ] [ Clear ]

▶ clicked + Java twice, then + SQL once
## 🛒 3 items
• Java × 2
• SQL × 1

▶ clicked Clear
## 🛒 0 items
""", level="expert",
 refs=[dict(title="react.dev: Extracting State Logic into a Reducer", url="https://react.dev/learn/extracting-state-logic-into-a-reducer"),
       dict(title="React reference: useReducer", url="https://react.dev/reference/react/useReducer")])

page("memo & useCallback", "Performance",
 "memo lets a child skip re-rendering when its props are the same as last time. Functions are new objects on every render, so pass a stable one with useCallback. Measure first; the React Compiler can add this memoization for you automatically.",
 ["parent re-renders", "props equal?", "yes → skip child", "no → render child"],
 """
import { memo, useCallback, useState } from "react";

const Chip = memo(function Chip({ label, onPick }) {
  console.log("render Chip", label);
  return (
    <button onClick={() => onPick(label)}>{label}</button>
  );
});

export default function Picker() {
  const [clicks, setClicks] = useState(0);
  const [picked, setPicked] = useState("none");

  // same function object on every render
  const handlePick = useCallback(
    label => setPicked(label), []
  );

  return (
    <div>
      <h2>Picked: {picked}</h2>
      <Chip label="Java" onPick={handlePick} />
      <Chip label="React" onPick={handlePick} />
      <button onClick={() => setClicks(c => c + 1)}>
        Clicks: {clicks}
      </button>
    </div>
  );
}
""", """
## Picked: none
[ Java ] [ React ] [ Clicks: 0 ]
console: render Chip Java · render Chip React

▶ clicked Clicks three times
[ Java ] [ React ] [ Clicks: 3 ]
console: (nothing, both Chips skipped ⚡)

▶ clicked React
## Picked: React
""", level="expert",
 refs=[dict(title="react.dev: React Compiler introduction", url="https://react.dev/learn/react-compiler/introduction"),
       dict(title="React reference: memo", url="https://react.dev/reference/react/memo"),
       dict(title="React reference: useCallback", url="https://react.dev/reference/react/useCallback")])

page("lazy & Suspense", "Code splitting",
 "lazy() loads a component's code only when it is first needed, so the first page download stays small. Wrap it in <Suspense> to show a fallback while that chunk is downloading. Declare lazy components at the top level of a module, never inside another component.",
 ["first render", "import() chunk", "fallback ⏳", "component ready"],
 """
// ── MarksChart.jsx (own file = own chunk) ──
// export default function MarksChart() {
//   return <ul><li>Neha 92</li><li>Ajay 88</li></ul>;
// }

// ── Report.jsx ──
import { lazy, Suspense, useState } from "react";

const MarksChart = lazy(() => import("./MarksChart.jsx"));

export default function Report() {
  const [show, setShow] = useState(false);
  return (
    <div>
      <h2>📊 Marks report</h2>
      <button onClick={() => setShow(true)}>
        Show chart
      </button>
      {show && (
        <Suspense fallback={<p>Loading chart… ⏳</p>}>
          <MarksChart />
        </Suspense>
      )}
    </div>
  );
}
""", """
## 📊 Marks report
[ Show chart ]

▶ clicked Show chart
Loading chart… ⏳

▶ MarksChart chunk downloaded
• Neha 92
• Ajay 88
""", level="expert",
 refs=[dict(title="React reference: lazy", url="https://react.dev/reference/react/lazy"),
       dict(title="React reference: Suspense", url="https://react.dev/reference/react/Suspense")])

page("Error Boundaries", "Resilience",
 "An error boundary catches errors thrown while rendering its children and shows a fallback instead of a blank page. It is still written as a class with getDerivedStateFromError (and componentDidCatch for logging). It does not catch errors inside event handlers or async code.",
 ["child throws", "boundary catches", "fallback UI", "rest of app works"],
 """
import { Component, useState } from "react";

class ErrorBoundary extends Component {
  state = { error: null };

  static getDerivedStateFromError(error) {
    return { error };              // switch to fallback
  }

  componentDidCatch(error, info) {
    console.error("logged:", error.message);
  }

  render() {
    if (this.state.error) {
      const msg = this.state.error.message;
      return <p>⚠️ Profile failed: {msg}</p>;
    }
    return this.props.children;
  }
}

function Profile({ user }) {
  // throws while rendering when user is null
  return <h2>👤 {user.name.toUpperCase()}</h2>;
}

export default function App() {
  const [user, setUser] = useState({ name: "Ajay" });
  return (
    <div>
      <ErrorBoundary>
        <Profile user={user} />
      </ErrorBoundary>
      <button onClick={() => setUser(null)}>
        Break it
      </button>
    </div>
  );
}
""", """
## 👤 AJAY
[ Break it ]

▶ clicked Break it
⚠️ Profile failed: Cannot read properties of null (reading 'name')
[ Break it ]
(only the boundary's part changed, the page still works)
""", level="expert",
 refs=[dict(title="react.dev: Understanding Your UI as a Tree", url="https://react.dev/learn/understanding-your-ui-as-a-tree"),
       dict(title="React reference: Component (error boundaries)", url="https://react.dev/reference/react/Component")])

page("useOptimistic", "React 19 (2024)",
 "useOptimistic shows the expected result right away while a slow action is still running. When the action ends, React swaps back to the real state, so if saving fails the optimistic value simply disappears.",
 ["click", "optimistic value now", "server saves", "real state replaces it"],
 """
import {
  useOptimistic, useState, startTransition
} from "react";

async function saveLike(current) {        // fake API, 1 s
  await new Promise(r => setTimeout(r, 1000));
  return current + 1;
}

export default function LikeButton() {
  const [likes, setLikes] = useState(41);
  const [shownLikes, addLike] = useOptimistic(
    likes,
    (current, amount) => current + amount
  );

  async function likeAction() {
    addLike(1);                          // instant UI
    const saved = await saveLike(likes);
    startTransition(() => setLikes(saved));
  }

  return (
    <form action={likeAction}>
      <button>❤️ {shownLikes}</button>
      {shownLikes !== likes && <small> saving…</small>}
    </form>
  );
}
""", """
[ ❤️ 41 ]

▶ clicked ❤️
[ ❤️ 42 ]  saving…

▶ 1 second later: server confirmed
[ ❤️ 42 ]

You finished the React notebook! 🎓
""", level="expert",
 refs=[dict(title="React reference: useOptimistic", url="https://react.dev/reference/react/useOptimistic"),
       dict(title="React reference: useTransition", url="https://react.dev/reference/react/useTransition"),
       dict(title="React reference: startTransition", url="https://react.dev/reference/react/startTransition")])

BOOK = dict(slug="react", title="React Notebook", subtitle="Components, hooks & React 19",
            color="#61dafb", accent="#20232a", icon="⚛️", language="jsx", sortOrder=3, pages=P)
