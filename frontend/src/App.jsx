import { useEffect, useState, useCallback } from "react";
import { api, session } from "./api.js";
import Background from "./components/Background.jsx";
import AuthScreen from "./components/AuthScreen.jsx";
import Shelf from "./components/Shelf.jsx";
import Notebook from "./components/Notebook.jsx";

export default function App() {
  const [user, setUser] = useState(session.username);
  const [guest, setGuest] = useState(false);
  const [books, setBooks] = useState([]);
  const [progress, setProgress] = useState({});
  const [openSlug, setOpenSlug] = useState(null);
  const [error, setError] = useState("");

  // Check the saved session is still valid
  useEffect(() => {
    if (session.token) {
      api.me().catch(() => {
        session.clear();
        setUser(null);
      });
    }
  }, []);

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
    setGuest(false);
    setOpenSlug(null);
    setProgress({});
  };

  const onProgress = useCallback((p) => {
    setProgress((prev) => ({ ...prev, [p.bookSlug]: p }));
  }, []);

  const signedIn = user || guest;

  return (
    <>
      <Background />
      {!signedIn && <AuthScreen onDone={onAuth} />}

      {signedIn && (
        <header className="topbar">
          <div className="logo" onClick={() => setOpenSlug(null)}>
            <span className="logo-cube">📚</span> Learn<b>Verse</b>
          </div>
          <div className="topbar-right">
            <span className="hello">
              {user ? <>👤 {user}</> : <>👻 Guest <small>(progress saved on this device)</small></>}
            </span>
            <button className="btn ghost" onClick={logout}>{user ? "Logout" : "Sign in"}</button>
          </div>
        </header>
      )}

      {signedIn && error && (
        <div className="error-banner">
          ⚠️ {error} <button className="btn small" onClick={loadAll}>Retry</button>
        </div>
      )}

      {signedIn && !openSlug && (
        <Shelf books={books} progress={progress} onOpen={setOpenSlug} username={user} />
      )}

      {signedIn && openSlug && (
        <Notebook
          key={openSlug}
          slug={openSlug}
          saved={progress[openSlug]}
          onClose={() => setOpenSlug(null)}
          onProgress={onProgress}
        />
      )}
    </>
  );
}
