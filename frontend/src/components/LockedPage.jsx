import { useState } from "react";
import { api } from "../api.js";

export const LEVEL_INFO = {
  basic: { icon: "🟢", label: "Basic", teaser: "" },
  advanced: {
    icon: "🔵",
    label: "Advanced",
    teaser: "An Advanced concept, with real code and output. Create a free account or log in to open it.",
  },
  expert: {
    icon: "💎",
    label: "Expert",
    teaser: "An Expert deep-dive for serious learners. Request Expert access to unlock all Expert pages.",
  },
};

export const levelInfo = (level) => LEVEL_INFO[level] || LEVEL_INFO.basic;

/**
 * Shown instead of the code when a page is above the visitor's level.
 * Advanced → log in (free). Expert → request access; an admin approves it.
 */
export default function LockedPage({ level, plan, me, onSignIn, onAccessChanged }) {
  const [message, setMessage] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [sent, setSent] = useState(false);

  if (level === "advanced" || plan === "guest") {
    return (
      <div className="locked">
        <div className="locked-icon">🔒</div>
        <h3>{level === "expert" ? "Expert page" : "Advanced page"}</h3>
        <p>
          Guests can read every 🟢 Basic page. <b>Create a free account</b> to unlock all 🔵 Advanced pages
          {level === "expert" ? ", then request 💎 Expert access" : ""}. Your progress is saved too.
        </p>
        <button className="btn primary big" onClick={onSignIn}>Log in / Sign up free →</button>
      </div>
    );
  }

  const status = sent ? "PENDING" : me?.requestStatus;

  const send = async () => {
    setBusy(true);
    setError("");
    try {
      await api.requestAccess(message);
      setSent(true);
      onAccessChanged?.();
    } catch (e) {
      setError(e.message);
    } finally {
      setBusy(false);
    }
  };

  if (status === "PENDING") {
    return (
      <div className="locked">
        <div className="locked-icon">⏳</div>
        <h3>Request sent</h3>
        <p>Your request for 💎 Expert access is waiting for the admin's approval. Once approved, every Expert page in every notebook opens for you.</p>
      </div>
    );
  }

  return (
    <div className="locked">
      <div className="locked-icon">💎</div>
      <h3>Expert content</h3>
      <p>
        Expert pages go deeper: performance, concurrency, internals and the newest features. Ask for access and the admin
        will review your request.
      </p>
      {status === "REJECTED" && <p className="locked-note">Your last request wasn't approved. You can send a new one.</p>}
      <textarea
        className="locked-input"
        placeholder="Optional: tell us what you want to learn"
        maxLength={500}
        value={message}
        onChange={(e) => setMessage(e.target.value)}
      />
      {error && <div className="form-error">{error}</div>}
      <button className="btn primary big" disabled={busy} onClick={send}>
        {busy ? "Sending…" : "Request Expert access 💎"}
      </button>
    </div>
  );
}
