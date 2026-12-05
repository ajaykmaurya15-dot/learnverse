import { useEffect, useState, useCallback } from "react";
import { api, session } from "./api.js";
import Background from "./components/Background.jsx";
import AuthScreen from "./components/AuthScreen.jsx";
import Shelf from "./components/Shelf.jsx";
import Notebook from "./components/Notebook.jsx";
import AdminPanel from "./components/AdminPanel.jsx";
import ThemeToggle from "./components/ThemeToggle.jsx";

const PLAN = {
  guest: { icon: "👻", label: "Guest", cls: "plan-guest" },
  member: { icon: "🔵", label: "Member", cls: "plan-member" },
  expert: { icon: "💎", label: "Expert", cls: "plan-expert" },
};

export default function App() {
  const [user, setUser] = useState(session.username);
  const [me, setMe] = useState(null); // { username, role, expertAccess, requestStatus }
  const [guest, setGuest] = useState(false);
  const [books, setBooks] = useState([]);
  const [progress, setProgress] = useState({});
  const [openSlug, setOpenSlug] = useState(null);
  const [adminOpen, setAdminOpen] = useState(false);
  const [error, setError] = useState("");

  const refreshMe = useCallback(async () => {
    if (!session.token) {
      setMe(null);
      return;
    }
    try {
      setMe(await api.me());
    } catch {
      session.clear();
      setUser(null);
      setMe(null);
    }
  }, []);

  useEffect(() => {
    refreshMe();
  }, [user, refreshMe]);

  const loadAll = useCallback(async () => {
    setError("");
    try {
      const [bookList, prog] = await Promise.all([api.listBooks(), api.getProgress()]);
      setBooks(bookList);
      setProgress(Object.fromEntries(prog.map((p) => [p.bookSlug, p])));
    } catch (e) {
      setError("Can't reach the server. Is the Java backend running on port 8080? (" + e.message + ")");
    }
  }, []);

  useEffect(() => {
    if (user || guest) loadAll();
  }, [user, guest, loadAll]);

  const onAuth = (res) => {
    if (res) {
      session.set(res);
      setUser(res.username);
      setGuest(false);
    } else {
      setGuest(true);
    }
  };

  const logout = async () => {
    await api.logout();
    session.clear();
    setUser(null);
    setMe(null);
    setGuest(false);
    setOpenSlug(null);
    setAdminOpen(false);
    setProgress({});
  };

  const onProgress = useCallback((p) => {
    setProgress((prev) => ({ ...prev, [p.bookSlug]: p }));
  }, []);

  const signedIn = user || guest;
  const plan = !user ? "guest" : me?.expertAccess ? "expert" : "member";
  const isAdmin = me?.role === "ADMIN";

  return (
    <>
      <Background />
      {!signedIn && (
        <>
          <ThemeToggle floating />
          <AuthScreen onDone={onAuth} />
        </>
      )}

      {signedIn && (
        <header className="topbar">
          <div className="logo" onClick={() => { setOpenSlug(null); setAdminOpen(false); }}>
            <span className="logo-cube">📚</span> Learn<b>Verse</b>
          </div>
          <div className="topbar-right">
            <ThemeToggle />
            <span className={`plan-chip ${PLAN[plan].cls}`} title={`Your plan: ${PLAN[plan].label}`}>
              {PLAN[plan].icon} <span className="plan-label">{PLAN[plan].label}</span>
            </span>
            {user && <span className="hello">{user}</span>}
            {isAdmin && (
              <button className="btn ghost" onClick={() => { setAdminOpen(true); setOpenSlug(null); }}>
                🛡<span className="btn-label"> Admin</span>
              </button>
            )}
            <button className="btn ghost" onClick={logout}>{user ? "Logout" : "Sign in"}</button>
          </div>
        </header>
      )}

      {signedIn && error && (
        <div className="error-banner">
          ⚠️ {error} <button className="btn small" onClick={loadAll}>Retry</button>
        </div>
      )}

      {signedIn && adminOpen && isAdmin && <AdminPanel onClose={() => setAdminOpen(false)} />}

      {signedIn && !adminOpen && !openSlug && (
        <Shelf books={books} progress={progress} onOpen={setOpenSlug} username={user} plan={plan} />
      )}

      {signedIn && !adminOpen && openSlug && (
        <Notebook
          key={openSlug}
          slug={openSlug}
          saved={progress[openSlug]}
          me={me}
          plan={plan}
          onClose={() => setOpenSlug(null)}
          onProgress={onProgress}
          onSignIn={logout}
          onAccessChanged={refreshMe}
        />
      )}
    </>
  );
}
