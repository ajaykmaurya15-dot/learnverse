import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App.jsx";
import "./styles.css";
import { applyTheme, initialTheme } from "./components/ThemeToggle.jsx";

// Set the theme before the first paint, so the page never flashes the wrong colours
applyTheme(initialTheme());

ReactDOM.createRoot(document.getElementById("root")).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
