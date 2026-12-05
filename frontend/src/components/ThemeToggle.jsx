import { useEffect, useState } from "react";

const KEY = "lv_theme";

/** The theme to start with: the saved choice, else the device's light/dark setting. */
export function initialTheme() {
  try {
    const saved = localStorage.getItem(KEY);
    if (saved === "light" || saved === "dark") return saved;
  } catch {
    /* storage unavailable */
  }
  return window.matchMedia?.("(prefers-color-scheme: light)").matches ? "light" : "dark";
}

export function applyTheme(theme) {
  document.documentElement.dataset.theme = theme;
  document.querySelector('meta[name="theme-color"]')?.setAttribute("content", theme === "light" ? "#f5f3fc" : "#070716");
}

/** ☀️ / 🌙 button that switches between the light and dark theme and remembers the choice. */
export default function ThemeToggle({ floating = false }) {
  const [theme, setTheme] = useState(() => document.documentElement.dataset.theme || initialTheme());

  useEffect(() => {
    applyTheme(theme);
    try {
      localStorage.setItem(KEY, theme);
    } catch {
      /* storage unavailable */
    }
  }, [theme]);

  const next = theme === "light" ? "dark" : "light";
  return (
    <button
      className={`theme-toggle ${floating ? "floating" : ""}`}
      onClick={() => setTheme(next)}
      title={`Switch to ${next} theme`}
      aria-label={`Switch to ${next} theme`}
    >
      {theme === "light" ? "🌙" : "☀️"}
    </button>
  );
}
