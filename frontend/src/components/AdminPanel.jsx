import { useCallback, useEffect, useState } from "react";
import { api } from "../api.js";

const TABS = [
  { key: "PENDING", label: "⏳ Waiting" },
  { key: "APPROVED", label: "✅ Approved" },
  { key: "REJECTED", label: "✖ Rejected" },
];

/** Admin page: approve or reject Expert access requests, and manage Expert users. */
export default function AdminPanel({ onClose }) {
  const [tab, setTab] = useState("PENDING");
  const [requests, setRequests] = useState([]);
  const [experts, setExperts] = useState([]);
  const [notes, setNotes] = useState({});
  const [busy, setBusy] = useState(null);
  const [error, setError] = useState("");

  const load = useCallback(async () => {
    setError("");
    try {
      const [r, e] = await Promise.all([api.adminRequests(tab), api.experts()]);
      setRequests(r);
      setExperts(e);
    } catch (err) {
      setError(err.message);
    }
  }, [tab]);

  useEffect(() => {
    load();
  }, [load]);

  const decide = async (id, approve) => {
    setBusy(id);
    try {
      await (approve ? api.approve(id, notes[id]) : api.reject(id, notes[id]));
      await load();
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(null);
    }
  };

  const revoke = async (u) => {
    if (!window.confirm(`Remove Expert access from ${u.username}?`)) return;
    try {
      await api.revoke(u.id);
      await load();
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <main className="admin">
      <div className="admin-head">
        <h1>🛡 Admin</h1>
        <button className="btn ghost" onClick={onClose}>← Shelf</button>
      </div>
      <p className="admin-sub">People who asked for 💎 Expert access. Approving unlocks every Expert page for them right away.</p>
      {error && <div className="error-banner">⚠️ {error}</div>}

      <div className="admin-tabs">
        {TABS.map((t) => (
          <button key={t.key} className={tab === t.key ? "on" : ""} onClick={() => setTab(t.key)}>{t.label}</button>
        ))}
        <button className="icon-btn" onClick={load} title="Refresh">⟳</button>
      </div>

      <div className="admin-list">
        {requests.length === 0 && <div className="admin-empty">Nothing here.</div>}
        {requests.map((r) => (
          <div key={r.id} className="admin-card">
            <div className="admin-card-top">
              <b>👤 {r.username}</b>
              <span className="admin-date">{new Date(r.createdAt).toLocaleString()}</span>
            </div>
            {r.message && <p className="admin-msg">“{r.message}”</p>}
            {r.status === "PENDING" ? (
              <>
                <input
                  className="admin-note"
                  placeholder="Note to the user (optional)"
                  maxLength={500}
                  value={notes[r.id] || ""}
                  onChange={(e) => setNotes({ ...notes, [r.id]: e.target.value })}
                />
                <div className="admin-actions">
                  <button className="btn primary" disabled={busy === r.id} onClick={() => decide(r.id, true)}>✅ Approve</button>
                  <button className="btn ghost" disabled={busy === r.id} onClick={() => decide(r.id, false)}>✖ Reject</button>
                </div>
              </>
            ) : (
              <div className="admin-decided">
                {r.status === "APPROVED" ? "✅ Approved" : "✖ Rejected"} by {r.decidedBy}
                {r.decidedAt && <> · {new Date(r.decidedAt).toLocaleString()}</>}
                {r.adminNote && <div className="admin-msg">Note: {r.adminNote}</div>}
              </div>
            )}
          </div>
        ))}
      </div>

      <h2 className="admin-h2">💎 Expert users ({experts.length})</h2>
      <div className="admin-list">
        {experts.length === 0 && <div className="admin-empty">No Expert users yet.</div>}
        {experts.map((u) => (
          <div key={u.id} className="admin-card admin-row">
            <b>👤 {u.username}</b>
            <button className="btn small ghost" onClick={() => revoke(u)}>Remove access</button>
          </div>
        ))}
      </div>
    </main>
  );
}
