// Talks to the Java backend. Logged-in users save progress in the database;
// guests keep progress in this browser (localStorage).
const BASE = import.meta.env.VITE_API_URL || "";
const TOKEN_KEY = "lv_token";
const USER_KEY = "lv_user";
const GUEST_KEY = "lv_guest_progress";

export const session = {
  get token() { return localStorage.getItem(TOKEN_KEY); },
  get username() { return localStorage.getItem(USER_KEY); },
  set({ token, username }) {
    localStorage.setItem(TOKEN_KEY, token);
    localStorage.setItem(USER_KEY, username);
  },
  clear() {
    localStorage.removeItem(TOKEN_KEY);
    localStorage.removeItem(USER_KEY);
  },
};

async function request(path, { method = "GET", body } = {}) {
  const headers = { "Content-Type": "application/json" };
  if (session.token) headers["X-Auth-Token"] = session.token;
  const res = await fetch(BASE + path, {
    method,
    headers,
    body: body ? JSON.stringify(body) : undefined,
  });
  const text = await res.text();
  const data = text ? JSON.parse(text) : null;
  if (!res.ok) {
    const err = new Error(data?.error || `Request failed (${res.status})`);
    err.status = res.status;
    throw err;
  }
  return data;
}

export const api = {
  listBooks: () => request("/api/books"),
  getBook: (slug) => request(`/api/books/${slug}`),

  register: (username, password) =>
    request("/api/auth/register", { method: "POST", body: { username, password } }),
  login: (username, password) =>
    request("/api/auth/login", { method: "POST", body: { username, password } }),
  me: () => request("/api/auth/me"),
  requestAccess: (message) => request("/api/access/request", { method: "POST", body: { message } }),

  // Admin only
  adminRequests: (status = "PENDING") => request(`/api/admin/requests?status=${status}`),
  approve: (id, note) => request(`/api/admin/requests/${id}/approve`, { method: "POST", body: { note } }),
  reject: (id, note) => request(`/api/admin/requests/${id}/reject`, { method: "POST", body: { note } }),
  experts: () => request("/api/admin/experts"),
  revoke: (userId) => request(`/api/admin/users/${userId}/revoke`, { method: "POST" }),
  logout: () => request("/api/auth/logout", { method: "POST" }).catch(() => {}),

  async getProgress() {
    if (!session.token) return Object.values(readGuest());
    return request("/api/progress");
  },

  async saveProgress(slug, currentPage, completedPages, pageCount) {
    if (!session.token) {
      const all = readGuest();
      const done = [...new Set([...(all[slug]?.completedPages || []), ...completedPages])].sort((a, b) => a - b);
      all[slug] = {
        bookSlug: slug,
        currentPage,
        completedPages: done,
        pageCount,
        percent: pageCount ? Math.round((done.length * 100) / pageCount) : 0,
        updatedAt: new Date().toISOString(),
      };
      localStorage.setItem(GUEST_KEY, JSON.stringify(all));
      return all[slug];
    }
    return request(`/api/progress/${slug}`, {
      method: "PUT",
      body: { currentPage, completedPages },
    });
  },
};

function readGuest() {
  try {
    return JSON.parse(localStorage.getItem(GUEST_KEY)) || {};
  } catch {
    return {};
  }
}
