import { useState } from "react";
import { api } from "../api.js";

export default function AuthScreen({ onDone }) {
  const [mode, setMode] = useState("login");
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  const submit = async (e) => {
    e.preventDefault();
    setBusy(true);
    setError("");
    try {
      const res = mode === "login" ? await api.login(username, password) : await api.register(username, password);
      onDone(res);
    } catch (err) {
      setError(err.status ? err.message : "Can't reach the server — is the backend running?");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="auth-wrap">
      <div className="auth-hero">
        <div className="hero-cube">
          <div className="face f1">☕</div>
          <div className="face f2">🗄️</div>
          <div className="face f3">⚛️</div>
          <div className="face f4">{"</>"}</div>
          <div className="face f5">💡</div>
          <div className="face f6">🚀</div>
        </div>
        <h1>
          Learn<span>Verse</span>
        </h1>
        <p>Flip open a notebook. Every page = one concept, real code and live output.<br />More seeing, less reading.</p>
      </div>

      <form className="auth-card" onSubmit={submit}>
        <div className="tabs">
          <button type="button" className={mode === "login" ? "on" : ""} onClick={() => setMode("login")}>Login</button>
          <button type="button" className={mode === "register" ? "on" : ""} onClick={() => setMode("register")}>Create account</button>
        </div>
        <label>
          Username
          <input value={username} onChange={(e) => setUsername(e.target.value)} placeholder="e.g. ajay_codes" autoFocus required minLength={3} />
        </label>
        <label>
          Password
          <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} placeholder="min 4 characters" required minLength={4} />
        </label>
        {error && <div className="form-error">{error}</div>}
        <button className="btn primary big" disabled={busy}>
          {busy ? "Please wait…" : mode === "login" ? "Enter LearnVerse 🚀" : "Create & start learning ✨"}
        </button>
        <button type="button" className="btn ghost" onClick={() => onDone(null)}>
          Just look around as a guest →
        </button>
        <p className="fine">Your checkpoint is saved, so every book reopens on the page where you left off.</p>
      </form>
    </div>
  );
}
