import type { Config } from "tailwindcss";

/**
 * Design tokens — trích xuất từ file tham chiếu Mobbin MCP (xem claude.md §3).
 * Giá trị màu thực nằm ở src/styles/tokens.css dưới dạng CSS variables;
 * ở đây chỉ map tên tiện ích Tailwind -> var() để đổi theme (dark/light) không cần build lại.
 */
const config: Config = {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        bg: {
          base: "var(--bg-base)",
          surface: "var(--bg-surface)",
          "surface-2": "var(--bg-surface-2)",
          inset: "var(--bg-inset)",
        },
        border: {
          subtle: "var(--border-subtle)",
          strong: "var(--border-strong)",
        },
        text: {
          primary: "var(--text-primary)",
          secondary: "var(--text-secondary)",
          tertiary: "var(--text-tertiary)",
        },
        accent: {
          DEFAULT: "var(--accent)",
          hover: "var(--accent-hover)",
          fg: "var(--accent-fg)",
        },
        success: "var(--success)",
        danger: "var(--danger)",
        info: "var(--info)",
        "tick-on": "var(--tick-on)",
      },
      borderRadius: {
        sm: "8px",
        md: "14px",
        lg: "20px",
        pill: "9999px",
      },
      fontFamily: {
        sans: [
          "Inter",
          "-apple-system",
          "Segoe UI",
          "Roboto",
          "Helvetica Neue",
          "Arial",
          "sans-serif",
        ],
      },
      fontSize: {
        // [size, { lineHeight, letterSpacing, fontWeight }]
        display: ["3.25rem", { lineHeight: "1.05", letterSpacing: "-0.03em", fontWeight: "700" }],
        h1: ["2rem", { lineHeight: "1.1", letterSpacing: "-0.02em", fontWeight: "700" }],
        h2: ["1.5rem", { lineHeight: "1.2", letterSpacing: "-0.02em", fontWeight: "650" }],
        h3: ["1.125rem", { lineHeight: "1.3", letterSpacing: "-0.01em", fontWeight: "600" }],
        body: ["0.9375rem", { lineHeight: "1.6" }],
        label: ["0.8125rem", { lineHeight: "1.4", fontWeight: "500" }],
        overline: ["0.75rem", { lineHeight: "1.4", letterSpacing: "0.06em", fontWeight: "600" }],
      },
      maxWidth: {
        container: "1120px",
        form: "480px",
        prose: "60ch",
      },
      transitionTimingFunction: {
        "out-soft": "cubic-bezier(0.22, 1, 0.36, 1)",
      },
    },
  },
  plugins: [],
};

export default config;
