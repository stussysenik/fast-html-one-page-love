#!/usr/bin/env python3
"""FastHTML One Page Love — type a brief, get a designed site, hosted live.

Frontend-first build: predetermined static designs, storytelling through
interaction. Dynamic generation wired in v0.2.
"""

from fasthtml.common import (
    FastHTML, H1, H2, H3, H4, P, A, Button, Form, Input, Textarea,
    Div, Span, Section, Article, Header, Footer, Nav, Main, Aside,
    Img, Video, Figure, Figcaption, Details, Summary, Code, Pre,
    Script, Style, Meta, Link, Title, fast_app,
    Dialog, Fieldset, Label, Select, Option,
    Br, Blockquote, Iframe, Ul, Li, NotStr,
)
from starlette.responses import Response
from datetime import datetime

# ═══════════════════════════════════════════════════════════════════════════════
# DESIGN SYSTEM
# ═══════════════════════════════════════════════════════════════════════════════

DESIGN_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
  --bg: #0a0a0b;
  --bg-elevated: #111113;
  --bg-surface: #18181b;
  --bg-hover: #1e1e22;
  --border: #27272a;
  --border-subtle: #1e1e22;
  --fg: #fafafa;
  --fg-muted: #a1a1aa;
  --fg-dim: #71717a;
  --accent: #6366f1;
  --accent-hover: #818cf8;
  --accent-subtle: rgba(99, 102, 241, 0.1);
  --success: #22c55e;
  --warning: #f59e0b;
  --danger: #ef4444;
  --radius-sm: 6px;
  --radius: 10px;
  --radius-lg: 16px;
  --radius-xl: 24px;
  --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, system-ui, sans-serif;
  --font-mono: 'JetBrains Mono', ui-monospace, monospace;
  --space-1: 0.25rem;
  --space-2: 0.5rem;
  --space-3: 0.75rem;
  --space-4: 1rem;
  --space-5: 1.25rem;
  --space-6: 1.5rem;
  --space-8: 2rem;
  --space-10: 2.5rem;
  --space-12: 3rem;
  --space-16: 4rem;
  --space-20: 5rem;
  --space-24: 6rem;
  --shadow-sm: 0 1px 2px rgba(0,0,0,0.3);
  --shadow: 0 4px 12px rgba(0,0,0,0.4);
  --shadow-lg: 0 12px 40px rgba(0,0,0,0.5);
  --shadow-glow: 0 0 40px rgba(99, 102, 241, 0.15);
  --transition: 150ms cubic-bezier(0.4, 0, 0.2, 1);
  --transition-slow: 300ms cubic-bezier(0.4, 0, 0.2, 1);
}

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html { font-size: 16px; scroll-behavior: smooth; }

body {
  background: var(--bg);
  color: var(--fg);
  font-family: var(--font-sans);
  line-height: 1.6;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  overflow-x: hidden;
}

::selection { background: var(--accent); color: white; }

/* ── Typography ─────────────────────────────────────────────────────────── */

h1, h2, h3, h4 {
  font-weight: 700;
  letter-spacing: -0.03em;
  line-height: 1.1;
}

h1 { font-size: clamp(2.5rem, 6vw, 4.5rem); font-weight: 800; }
h2 { font-size: clamp(1.75rem, 4vw, 2.75rem); }
h3 { font-size: 1.25rem; }
h4 { font-size: 1rem; }

p { color: var(--fg-muted); }

a { color: var(--accent); text-decoration: none; transition: color var(--transition); }
a:hover { color: var(--accent-hover); }

.text-mono { font-family: var(--font-mono); font-size: 0.8125rem; }
.text-dim { color: var(--fg-dim); }
.text-muted { color: var(--fg-muted); }
.text-gradient {
  background: linear-gradient(135deg, var(--fg) 0%, var(--fg-muted) 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.text-gradient-accent {
  background: linear-gradient(135deg, var(--accent) 0%, #a78bfa 50%, #ec4899 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

/* ── Layout ──────────────────────────────────────────────────────────────── */

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 var(--space-6);
}

.container-narrow {
  max-width: 720px;
  margin: 0 auto;
  padding: 0 var(--space-6);
}

.container-wide {
  max-width: 1400px;
  margin: 0 auto;
  padding: 0 var(--space-6);
}

/* ── Navigation ─────────────────────────────────────────────────────────── */

.nav {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 100;
  background: rgba(10, 10, 11, 0.8);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--border-subtle);
}

.nav-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 64px;
}

.nav-logo {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  font-weight: 700;
  font-size: 1.125rem;
  color: var(--fg);
}

.nav-logo:hover { color: var(--fg); }

.nav-logo__mark {
  width: 28px;
  height: 28px;
  background: linear-gradient(135deg, var(--accent), #a78bfa);
  border-radius: var(--radius-sm);
  display: grid;
  place-items: center;
  font-size: 0.875rem;
  font-weight: 800;
  color: white;
}

.nav-links {
  display: flex;
  align-items: center;
  gap: var(--space-8);
}

.nav-links a {
  color: var(--fg-muted);
  font-size: 0.875rem;
  font-weight: 500;
  transition: color var(--transition);
}

.nav-links a:hover { color: var(--fg); }

.nav-actions {
  display: flex;
  align-items: center;
  gap: var(--space-3);
}

/* ── Buttons ────────────────────────────────────────────────────────────── */

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-2);
  padding: var(--space-2) var(--space-5);
  font-family: var(--font-sans);
  font-size: 0.875rem;
  font-weight: 600;
  border: 1px solid transparent;
  border-radius: var(--radius);
  cursor: pointer;
  transition: all var(--transition);
  white-space: nowrap;
  text-decoration: none;
}

.btn:hover { text-decoration: none; }

.btn--primary {
  background: var(--accent);
  color: white;
  box-shadow: var(--shadow-sm), inset 0 1px 0 rgba(255,255,255,0.1);
}

.btn--primary:hover {
  background: var(--accent-hover);
  transform: translateY(-1px);
  box-shadow: var(--shadow), var(--shadow-glow);
  color: white;
}

.btn--secondary {
  background: var(--bg-surface);
  color: var(--fg);
  border-color: var(--border);
}

.btn--secondary:hover {
  background: var(--bg-hover);
  border-color: var(--fg-dim);
  color: var(--fg);
}

.btn--ghost {
  background: transparent;
  color: var(--fg-muted);
}

.btn--ghost:hover {
  background: var(--bg-surface);
  color: var(--fg);
}

.btn--lg {
  padding: var(--space-3) var(--space-6);
  font-size: 1rem;
  border-radius: var(--radius-lg);
}

.btn--sm {
  padding: var(--space-1) var(--space-3);
  font-size: 0.8125rem;
}

.btn--icon {
  width: 36px;
  height: 36px;
  padding: 0;
  border-radius: var(--radius);
}

/* ── Hero ────────────────────────────────────────────────────────────────── */

.hero {
  padding: calc(64px + var(--space-24)) 0 var(--space-24);
  text-align: center;
  position: relative;
}

.hero::before {
  content: '';
  position: absolute;
  top: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 800px;
  height: 600px;
  background: radial-gradient(ellipse at center, rgba(99, 102, 241, 0.08) 0%, transparent 70%);
  pointer-events: none;
}

.hero__eyebrow {
  display: inline-flex;
  align-items: center;
  gap: var(--space-2);
  padding: var(--space-1) var(--space-3);
  background: var(--accent-subtle);
  border: 1px solid rgba(99, 102, 241, 0.2);
  border-radius: 999px;
  font-family: var(--font-mono);
  font-size: 0.75rem;
  font-weight: 500;
  color: var(--accent-hover);
  margin-bottom: var(--space-6);
}

.hero__title {
  max-width: 12ch;
  margin: 0 auto var(--space-6);
}

.hero__subtitle {
  max-width: 52ch;
  margin: 0 auto var(--space-10);
  font-size: 1.125rem;
  color: var(--fg-muted);
}

.hero__actions {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-3);
  margin-bottom: var(--space-16);
}

.hero__proof {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-4);
  color: var(--fg-dim);
  font-size: 0.875rem;
}

.hero__proof-avatars {
  display: flex;
}

.hero__proof-avatars span {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  border: 2px solid var(--bg);
  margin-left: -8px;
  background: linear-gradient(135deg, var(--accent), #a78bfa);
}

.hero__proof-avatars span:first-child { margin-left: 0; }

/* ── Demo Preview ───────────────────────────────────────────────────────── */

.demo {
  position: relative;
  max-width: 1000px;
  margin: 0 auto;
}

.demo__window {
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  overflow: hidden;
  box-shadow: var(--shadow-lg);
}

.demo__chrome {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  padding: var(--space-3) var(--space-4);
  border-bottom: 1px solid var(--border);
  background: var(--bg-surface);
}

.demo__chrome-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: var(--border);
}

.demo__chrome-dot:nth-child(1) { background: #ef4444; }
.demo__chrome-dot:nth-child(2) { background: #f59e0b; }
.demo__chrome-dot:nth-child(3) { background: #22c55e; }

.demo__chrome-url {
  flex: 1;
  text-align: center;
  font-family: var(--font-mono);
  font-size: 0.75rem;
  color: var(--fg-dim);
  background: var(--bg);
  padding: var(--space-1) var(--space-3);
  border-radius: var(--radius-sm);
  margin: 0 var(--space-8);
}

.demo__content {
  padding: 0;
  min-height: 500px;
  background: white;
}

/* ── Features ────────────────────────────────────────────────────────────── */

.features {
  padding: var(--space-24) 0;
}

.features__grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
  gap: var(--space-4);
}

.feature-card {
  padding: var(--space-6);
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  transition: all var(--transition);
}

.feature-card:hover {
  border-color: var(--fg-dim);
  transform: translateY(-2px);
  box-shadow: var(--shadow);
}

.feature-card__icon {
  width: 40px;
  height: 40px;
  display: grid;
  place-items: center;
  background: var(--accent-subtle);
  border-radius: var(--radius);
  font-size: 1.25rem;
  margin-bottom: var(--space-4);
}

.feature-card h3 {
  font-size: 1rem;
  margin-bottom: var(--space-2);
}

.feature-card p {
  font-size: 0.875rem;
  color: var(--fg-muted);
  line-height: 1.6;
}

/* ── Showcase ────────────────────────────────────────────────────────────── */

.showcase {
  padding: var(--space-24) 0;
}

.showcase__header {
  text-align: center;
  margin-bottom: var(--space-12);
}

.showcase__grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(360px, 1fr));
  gap: var(--space-6);
}

.showcase-card {
  position: relative;
  border-radius: var(--radius-lg);
  overflow: hidden;
  border: 1px solid var(--border);
  transition: all var(--transition-slow);
  cursor: pointer;
}

.showcase-card:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-lg);
  border-color: var(--accent);
}

.showcase-card__preview {
  aspect-ratio: 16 / 10;
  background: var(--bg-surface);
  position: relative;
  overflow: hidden;
}

.showcase-card__info {
  padding: var(--space-4) var(--space-5);
  background: var(--bg-elevated);
  border-top: 1px solid var(--border);
}

.showcase-card__info h3 {
  font-size: 0.9375rem;
  margin-bottom: var(--space-1);
}

.showcase-card__info p {
  font-size: 0.8125rem;
  color: var(--fg-dim);
}

.showcase-card__tag {
  position: absolute;
  top: var(--space-3);
  right: var(--space-3);
  padding: var(--space-1) var(--space-2);
  background: rgba(0,0,0,0.6);
  backdrop-filter: blur(8px);
  border-radius: var(--radius-sm);
  font-family: var(--font-mono);
  font-size: 0.6875rem;
  font-weight: 500;
  color: var(--fg);
}

/* ── Pricing ─────────────────────────────────────────────────────────────── */

.pricing {
  padding: var(--space-24) 0;
}

.pricing__grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: var(--space-4);
  max-width: 800px;
  margin: 0 auto;
}

.price-card {
  padding: var(--space-8);
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  border-radius: var(--radius-xl);
  text-align: center;
  position: relative;
}

.price-card--featured {
  border-color: var(--accent);
  box-shadow: var(--shadow-glow);
}

.price-card--featured::before {
  content: 'Most popular';
  position: absolute;
  top: -12px;
  left: 50%;
  transform: translateX(-50%);
  padding: var(--space-1) var(--space-3);
  background: var(--accent);
  border-radius: 999px;
  font-size: 0.75rem;
  font-weight: 600;
  color: white;
}

.price-card__amount {
  font-size: 3rem;
  font-weight: 800;
  letter-spacing: -0.04em;
  margin: var(--space-4) 0 var(--space-2);
}

.price-card__period {
  color: var(--fg-dim);
  font-size: 0.875rem;
  margin-bottom: var(--space-6);
}

.price-card__features {
  list-style: none;
  text-align: left;
  margin-bottom: var(--space-8);
}

.price-card__features li {
  padding: var(--space-2) 0;
  color: var(--fg-muted);
  font-size: 0.875rem;
  display: flex;
  align-items: center;
  gap: var(--space-2);
}

.price-card__features li::before {
  content: '→';
  color: var(--accent);
  font-weight: 600;
}

/* ── CTA ─────────────────────────────────────────────────────────────────── */

.cta {
  padding: var(--space-24) 0;
  text-align: center;
}

.cta__box {
  max-width: 600px;
  margin: 0 auto;
  padding: var(--space-12);
  background: linear-gradient(135deg, var(--bg-elevated), var(--bg-surface));
  border: 1px solid var(--border);
  border-radius: var(--radius-xl);
  position: relative;
  overflow: hidden;
}

.cta__box::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: radial-gradient(ellipse at center, rgba(99, 102, 241, 0.06) 0%, transparent 60%);
  pointer-events: none;
}

/* ── Footer ──────────────────────────────────────────────────────────────── */

.footer {
  padding: var(--space-12) 0;
  border-top: 1px solid var(--border);
}

.footer__inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: var(--space-4);
}

.footer__links {
  display: flex;
  gap: var(--space-6);
}

.footer__links a {
  color: var(--fg-dim);
  font-size: 0.8125rem;
}

.footer__links a:hover { color: var(--fg); }

/* ── Auth ────────────────────────────────────────────────────────────────── */

.auth {
  min-height: 100vh;
  display: grid;
  grid-template-columns: 1fr 1fr;
}

.auth__brand {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: var(--space-12);
  background: linear-gradient(135deg, var(--bg-elevated), var(--bg-surface));
  border-right: 1px solid var(--border);
  position: relative;
}

.auth__brand::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: radial-gradient(ellipse at top left, rgba(99, 102, 241, 0.08) 0%, transparent 50%);
  pointer-events: none;
}

.auth__form {
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: var(--space-12);
  max-width: 400px;
  margin: 0 auto;
  width: 100%;
}

.auth__form h1 {
  font-size: 1.75rem;
  margin-bottom: var(--space-2);
}

.auth__form > p {
  margin-bottom: var(--space-8);
}

/* ── Form Fields ─────────────────────────────────────────────────────────── */

.field {
  margin-bottom: var(--space-4);
}

.field label {
  display: block;
  font-size: 0.8125rem;
  font-weight: 500;
  color: var(--fg-muted);
  margin-bottom: var(--space-2);
}

.field input,
.field textarea,
.field select {
  width: 100%;
  padding: var(--space-3) var(--space-4);
  background: var(--bg-surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  color: var(--fg);
  font-family: var(--font-sans);
  font-size: 0.9375rem;
  transition: all var(--transition);
}

.field input:focus,
.field textarea:focus,
.field select:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-subtle);
}

.field input::placeholder,
.field textarea::placeholder {
  color: var(--fg-dim);
}

.field textarea {
  resize: vertical;
  min-height: 120px;
}

/* ── Dashboard ───────────────────────────────────────────────────────────── */

.dashboard {
  padding-top: 64px;
}

.dashboard__header {
  padding: var(--space-10) 0;
  border-bottom: 1px solid var(--border);
  margin-bottom: var(--space-8);
}

.dashboard__header h1 {
  font-size: 1.75rem;
  margin-bottom: var(--space-2);
}

.dashboard__grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: var(--space-4);
}

.site-card {
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  overflow: hidden;
  transition: all var(--transition);
}

.site-card:hover {
  border-color: var(--fg-dim);
  transform: translateY(-2px);
}

.site-card__preview {
  aspect-ratio: 16 / 10;
  background: var(--bg-surface);
  position: relative;
}

.site-card__body {
  padding: var(--space-4) var(--space-5);
}

.site-card__body h3 {
  font-size: 0.9375rem;
  margin-bottom: var(--space-1);
}

.site-card__url {
  font-family: var(--font-mono);
  font-size: 0.75rem;
  color: var(--fg-dim);
}

.site-card__status {
  display: inline-flex;
  align-items: center;
  gap: var(--space-1);
  font-size: 0.6875rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-top: var(--space-3);
}

.site-card__status--live { color: var(--success); }
.site-card__status--draft { color: var(--fg-dim); }

.site-card__status::before {
  content: '';
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: currentColor;
}

/* ── Generator ───────────────────────────────────────────────────────────── */

.generator {
  padding-top: 64px;
  min-height: 100vh;
}

.generator__layout {
  display: grid;
  grid-template-columns: 400px 1fr;
  min-height: calc(100vh - 64px);
}

.generator__panel {
  padding: var(--space-8);
  border-right: 1px solid var(--border);
  background: var(--bg-elevated);
  display: flex;
  flex-direction: column;
}

.generator__panel h2 {
  font-size: 1.25rem;
  margin-bottom: var(--space-2);
}

.generator__panel > p {
  font-size: 0.875rem;
  margin-bottom: var(--space-8);
}

.generator__form {
  flex: 1;
}

.generator__preview {
  display: flex;
  flex-direction: column;
  background: var(--bg-surface);
}

.generator__preview-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: var(--space-3) var(--space-5);
  border-bottom: 1px solid var(--border);
  background: var(--bg-elevated);
}

.generator__preview-frame {
  flex: 1;
  border: none;
  width: 100%;
  background: white;
}

/* ── Steps ───────────────────────────────────────────────────────────────── */

.steps {
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
  margin-bottom: var(--space-8);
}

.step {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  padding: var(--space-3) var(--space-4);
  border-radius: var(--radius);
  font-size: 0.875rem;
  font-weight: 500;
  color: var(--fg-dim);
  transition: all var(--transition);
}

.step--active {
  background: var(--accent-subtle);
  color: var(--accent-hover);
}

.step--done {
  color: var(--success);
}

.step__num {
  width: 24px;
  height: 24px;
  display: grid;
  place-items: center;
  border-radius: 50%;
  background: var(--bg-surface);
  border: 1px solid var(--border);
  font-family: var(--font-mono);
  font-size: 0.75rem;
  font-weight: 600;
}

.step--active .step__num {
  background: var(--accent);
  border-color: var(--accent);
  color: white;
}

.step--done .step__num {
  background: var(--success);
  border-color: var(--success);
  color: white;
}

/* ── Toast ───────────────────────────────────────────────────────────────── */

.toast {
  position: fixed;
  bottom: var(--space-6);
  right: var(--space-6);
  padding: var(--space-4) var(--space-6);
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  box-shadow: var(--shadow-lg);
  font-size: 0.875rem;
  font-weight: 500;
  z-index: 200;
  animation: slideUp 0.3s ease-out;
}

@keyframes slideUp {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.fade-in { animation: fadeIn 0.4s ease-out; }

/* ── Scroll reveal ───────────────────────────────────────────────────────── */

.reveal-pending {
  opacity: 0;
  transform: translateY(20px);
  transition: opacity 0.6s ease-out, transform 0.6s ease-out;
}

.revealed {
  opacity: 1;
  transform: translateY(0);
}

.feature-card:nth-child(2), .showcase-card:nth-child(2), .price-card:nth-child(2) { transition-delay: 0.1s; }
.feature-card:nth-child(3), .showcase-card:nth-child(3) { transition-delay: 0.2s; }
.feature-card:nth-child(4) { transition-delay: 0.3s; }
.feature-card:nth-child(5) { transition-delay: 0.4s; }
.feature-card:nth-child(6) { transition-delay: 0.5s; }

/* ── Micro-interactions ──────────────────────────────────────────────────── */

.btn--primary:active { transform: translateY(0) scale(0.98); }
.btn--secondary:active { transform: scale(0.98); }

.btn--primary[disabled] {
  opacity: 0.7;
  cursor: wait;
}

/* ── Generating state ────────────────────────────────────────────────────── */

@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.5; }
}

.generating { animation: pulse 1.5s ease-in-out infinite; }

/* ── Published site chrome ───────────────────────────────────────────────── */

.published {
  padding-top: 64px;
  min-height: 100vh;
  background: white;
}

.published__bar {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 100;
  background: rgba(10, 10, 11, 0.9);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--border);
}

.published__bar-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 56px;
  padding: 0 var(--space-6);
}

.published__badge {
  display: inline-flex;
  align-items: center;
  gap: var(--space-2);
  padding: var(--space-1) var(--space-3);
  background: rgba(34, 197, 94, 0.1);
  border: 1px solid rgba(34, 197, 94, 0.3);
  border-radius: 999px;
  font-family: var(--font-mono);
  font-size: 0.6875rem;
  font-weight: 600;
  color: var(--success);
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.published__badge::before {
  content: '';
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--success);
  animation: pulse 2s ease-in-out infinite;
}

/* ── Responsive ─────────────────────────────────────────────────────────── */

@media (max-width: 900px) {
  .auth { grid-template-columns: 1fr; }
  .auth__brand { display: none; }
  .generator__layout { grid-template-columns: 1fr; }
  .generator__panel { border-right: none; border-bottom: 1px solid var(--border); }
  .hero__actions { flex-direction: column; }
  .nav-links { display: none; }
}

@media (max-width: 600px) {
  .container, .container-narrow, .container-wide { padding: 0 var(--space-4); }
  .hero { padding-top: calc(64px + var(--space-16)); }
  .showcase__grid { grid-template-columns: 1fr; }
  .pricing__grid { grid-template-columns: 1fr; }
}
"""

# ═══════════════════════════════════════════════════════════════════════════════
# IMPORT VALORIC KERNEL
# ═══════════════════════════════════════════════════════════════════════════════

import sys as _sys
import importlib.util as _spec

# Load valoric from its installed path
_valoric_path = '/data/fasthtml-valoric'
if _valoric_path not in _sys.path:
    _sys.path.insert(0, _valoric_path)

from valoric.kernel.rng import mulberry32
from valoric.kernel.shuffle import shuffle, validate
from valoric.kernel.compile import compile as valoric_compile
from valoric.nlp.extract import extract_brief, brief_to_shuffle_kwargs


def generate_site(brief_text: str) -> dict:
    """Generate a site from a brief using the valoric kernel.
    Returns {html, css, seed, mood, archetypes}."""
    b = extract_brief(brief_text)
    bp = shuffle(mulberry32(b.seed), **brief_to_shuffle_kwargs(b))
    out = valoric_compile(bp)
    return {
        'html': out['html'],
        'css': out['css'],
        'accent': out['accent'],
        'mood': out['mood'],
        'seed': bp.seed,
        'archetypes': [s.archetype for s in bp.sections],
        'n_sections': len(bp.sections),
        'brief_data': b,
    }


# ═══════════════════════════════════════════════════════════════════════════════
# DOCUMENT RENDERER — converts kernel output to readable document format
# ═══════════════════════════════════════════════════════════════════════════════

DOCUMENT_CSS = """
/* ── Document Layout ─────────────────────────────────────────────────────── */

.doc {
  display: grid;
  grid-template-columns: 240px 1fr;
  min-height: 100vh;
}

/* ── Table of Contents (left) ────────────────────────────────────────────── */

.doc__toc {
  position: sticky;
  top: 0;
  height: 100vh;
  overflow-y: auto;
  padding: 3rem 1.5rem 2rem 2rem;
  border-right: 1px solid var(--doc-border);
  background: var(--doc-surface);
}

.doc__toc-title {
  font-family: var(--doc-mono);
  font-size: 0.6875rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--doc-fg-dim);
  margin-bottom: 1.5rem;
}

.doc__toc ul {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.doc__toc a {
  display: block;
  padding: 0.375rem 0.75rem;
  font-size: 0.8125rem;
  color: var(--doc-fg-muted);
  border-radius: 4px;
  text-decoration: none;
  transition: all 0.15s;
  border-left: 2px solid transparent;
  margin-left: -2px;
}

.doc__toc a:hover {
  color: var(--doc-fg);
  background: var(--doc-bg);
}

.doc__toc a.active {
  color: var(--doc-accent);
  border-left-color: var(--doc-accent);
  background: var(--doc-bg);
}

.doc__toc-num {
  font-family: var(--doc-mono);
  font-size: 0.6875rem;
  color: var(--doc-fg-dim);
  margin-right: 0.5rem;
}

/* ── Content (right) ─────────────────────────────────────────────────────── */

.doc__content {
  padding: 3rem 4rem 4rem;
  max-width: 680px;
  margin: 0 auto;
  width: 100%;
}

/* Title block */
.doc__title {
  margin-bottom: 3rem;
  padding-bottom: 2rem;
  border-bottom: 1px solid var(--doc-border);
}

.doc__title h1 {
  font-family: var(--doc-display);
  font-size: clamp(2rem, 4vw, 2.75rem);
  font-weight: 700;
  letter-spacing: -0.03em;
  line-height: 1.1;
  color: var(--doc-fg);
  margin-bottom: 0.75rem;
}

.doc__title p {
  font-size: 1.0625rem;
  color: var(--doc-fg-muted);
  max-width: 48ch;
}

.doc__meta {
  display: flex;
  gap: 1.5rem;
  margin-top: 1.5rem;
  font-family: var(--doc-mono);
  font-size: 0.6875rem;
  color: var(--doc-fg-dim);
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

/* Section */
.doc__section {
  margin-bottom: 3rem;
  padding-top: 1rem;
}

.doc__section-head {
  display: flex;
  align-items: baseline;
  gap: 1rem;
  margin-bottom: 1.25rem;
}

.doc__section-num {
  font-family: var(--doc-mono);
  font-size: 0.6875rem;
  font-weight: 600;
  color: var(--doc-accent);
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.doc__section-head h2 {
  font-family: var(--doc-display);
  font-size: 1.375rem;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: var(--doc-fg);
}

.doc__section-body {
  font-size: 1rem;
  line-height: 1.7;
  color: var(--doc-fg-muted);
}

.doc__section-body p {
  margin-bottom: 1rem;
  color: var(--doc-fg-muted);
}

.doc__section-body p:last-child {
  margin-bottom: 0;
}

/* ── Responsive ─────────────────────────────────────────────────────────── */

@media (max-width: 800px) {
  .doc { grid-template-columns: 1fr; }
  .doc__toc {
    position: relative;
    height: auto;
    border-right: none;
    border-bottom: 1px solid var(--doc-border);
    padding: 1.5rem;
  }
  .doc__toc ul { flex-direction: row; flex-wrap: wrap; gap: 0.5rem; }
  .doc__content { padding: 2rem 1.5rem; }
}
"""


def render_document_site(gen: dict) -> str:
    """Convert valoric kernel output into a readable document-style site.
    
    Information architecture on the left (TOC), content on the right.
    Meant to be read, not scrolled.
    """
    import re
    html = gen['html']
    
    # Extract sections from valoric output
    sections = re.findall(r'<section[^>]*>(.*?)</section>', html, re.DOTALL)
    
    # Build TOC items from section archetypes
    archetype_labels = {
        'hero': 'Introduction', 'masthead': 'Overview', 'stack': 'Details',
        'split': 'Comparison', 'strip': 'Gallery', 'collage': 'Showcase',
        'interlude': 'Break', 'ledger': 'Records', 'offset-stack': 'Notes',
        'full-bleed': 'Feature',
    }
    
    toc_items = []
    content_parts = []
    
    for i, sec in enumerate(sections):
        archetype = gen['archetypes'][i] if i < len(gen['archetypes']) else 'stack'
        label = archetype_labels.get(archetype, f'Section {i+1}')
        
        # Extract text content from section
        text_content = re.sub(r'<[^>]+>', ' ', sec)
        text_content = re.sub(r'\s+', ' ', text_content).strip()
        
        # Extract headline if present
        headline_match = re.search(r'<h[12][^>]*>(.*?)</h[12]>', sec, re.DOTALL)
        headline = re.sub(r'<[^>]+>', '', headline_match.group(1)).strip() if headline_match else label
        
        # For the first section, use as title block
        if i == 0:
            toc_items.append((i, label, f'sec-{i}'))
            # Build title section
            paragraphs = re.findall(r'<p[^>]*>(.*?)</p>', sec, re.DOTALL)
            para_texts = [re.sub(r'<[^>]+>', '', p).strip() for p in paragraphs]
            para_texts = [p for p in para_texts if p]
            
            content_parts.append(f'''<div class="doc__title">
  <h1>{headline}</h1>
  <p>{para_texts[0] if para_texts else ''}</p>
  <div class="doc__meta">
    <span>{gen['mood']}</span>
    <span>{gen['n_sections']} parts</span>
    <span>seed {gen['seed']}</span>
  </div>
</div>''')
        else:
            toc_items.append((i, label, f'sec-{i}'))
            
            # Build readable section
            section_paragraphs = re.findall(r'<p[^>]*>(.*?)</p>', sec, re.DOTALL)
            para_html = '\n'.join(
                f'    <p>{re.sub(r"<[^>]+>", "", p).strip()}</p>'
                for p in section_paragraphs
                if re.sub(r'<[^>]+>', '', p).strip()
            )
            
            content_parts.append(f'''<section class="doc__section" id="sec-{i}">
  <div class="doc__section-head">
    <span class="doc__section-num">{i:02d}</span>
    <h2>{headline}</h2>
  </div>
  <div class="doc__section-body">
{para_html}
  </div>
</section>''')
    
    # Build TOC
    toc_html = '\n'.join(
        f'    <li><a href="#{anchor}"><span class="doc__toc-num">{i:02d}</span>{label}</a></li>'
        for i, label, anchor in toc_items
    )
    
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>document · seed {gen['seed']}</title>
<style>
:root {{
  --doc-bg: #fafafa;
  --doc-surface: #f4f4f5;
  --doc-border: #e4e4e7;
  --doc-fg: #18181b;
  --doc-fg-muted: #52525b;
  --doc-fg-dim: #a1a1aa;
  --doc-accent: #6366f1;
  --doc-display: Georgia, 'Times New Roman', serif;
  --doc-body: 'Inter', system-ui, sans-serif;
  --doc-mono: 'JetBrains Mono', monospace;
}}
{DOCUMENT_CSS}
</style>
</head><body>
<div class="doc">
  <nav class="doc__toc">
    <div class="doc__toc-title">Contents</div>
    <ul>
{toc_html}
    </ul>
  </nav>
  <main class="doc__content">
{chr(10).join(content_parts)}
  </main>
</div>
<script>
// Active section highlight
const observer = new IntersectionObserver((entries) => {{
  entries.forEach(e => {{
    if (e.isIntersecting) {{
      document.querySelectorAll('.doc__toc a').forEach(a => a.classList.remove('active'));
      const link = document.querySelector(`.doc__toc a[href="#${{e.target.id}}"]`);
      if (link) link.classList.add('active');
    }}
  }});
}}, {{ rootMargin: '-20% 0px -60% 0px' }});
document.querySelectorAll('.doc__section').forEach(s => observer.observe(s));
// Smooth scroll
document.querySelectorAll('.doc__toc a').forEach(a => {{
  a.addEventListener('click', (e) => {{
    e.preventDefault();
    document.querySelector(a.getAttribute('href')).scrollIntoView({{ behavior: 'smooth' }});
  }});
}});
</script>
</body></html>'''

app, rt = fast_app(
    pico=False,
    hdrs=(
        Meta(name="charset", content="utf-8"),
        Meta(name="viewport", content="width=device-width, initial-scale=1"),
        Meta(name="theme-color", content="#0a0a0b"),
        Link(rel="icon", href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='20' fill='%236366f1'/><text x='50' y='68' font-size='50' font-weight='bold' text-anchor='middle' fill='white' font-family='system-ui'>F</text></svg>"),
        Style(DESIGN_CSS),
        Script(src="https://cdn.jsdelivr.net/npm/htmx.org@2.0.7/dist/htmx.js"),
        Script(src="https://unpkg.com/htmx-ext-sse@2.2.2/sse.js"),
        Script("""
// ── Scroll reveal ───────────────────────────────────────────
const io = new IntersectionObserver((entries) => {
  entries.forEach(e => {
    if (e.isIntersecting) {
      e.target.classList.add('revealed');
      io.unobserve(e.target);
    }
  });
}, { threshold: 0.1 });

document.addEventListener('DOMContentLoaded', () => {
  // Reveal elements
  document.querySelectorAll('.feature-card, .showcase-card, .price-card, .site-card, .step').forEach(el => {
    el.classList.add('reveal-pending');
    io.observe(el);
  });

  // Smooth scroll for anchor links
  document.querySelectorAll('a[href^="#"]').forEach(a => {
    a.addEventListener('click', (e) => {
      const target = document.querySelector(a.getAttribute('href'));
      if (target) { e.preventDefault(); target.scrollIntoView({ behavior: 'smooth' }); }
    });
  });

  // Generator: simulate "generating" state on submit
  const genForm = document.querySelector('.generator__form form');
  if (genForm) {
    genForm.addEventListener('submit', () => {
      const btn = genForm.querySelector('button[type="submit"]');
      if (btn) { btn.textContent = 'Generating...'; btn.disabled = true; }
    });
  }
});
"""),
    ),
    htmlkw={"lang": "en", "class": "dark"},
)

# ═══════════════════════════════════════════════════════════════════════════════
# MOCK DATA — predetermined designs for frontend storytelling
# ═══════════════════════════════════════════════════════════════════════════════

SITES = [
    {
        "id": "roastly",
        "name": "Roastly",
        "url": "roastly.getfast-html.com",
        "type": "Coffee Subscription",
        "status": "live",
        "brief": "a landing page for a coffee subscription called Roastly",
        "theme": {"bg": "#fdf8f3", "fg": "#1a1a1a", "accent": "#c2410c", "font": "serif"},
    },
    {
        "id": "linear",
        "name": "DesignFlow",
        "url": "designflow.getfast-html.com",
        "type": "Design Tool",
        "status": "live",
        "brief": "a project management tool for design teams",
        "theme": {"bg": "#09090b", "fg": "#fafafa", "accent": "#6366f1", "font": "sans"},
    },
    {
        "id": "verdant",
        "name": "Verdant",
        "url": "verdant.getfast-html.com",
        "type": "Plant Shop",
        "status": "draft",
        "brief": "a plant shop with earth tones and editorial feel",
        "theme": {"bg": "#f5f5f0", "fg": "#1c1917", "accent": "#4d7c0f", "font": "serif"},
    },
]

FEATURES = [
    {"icon": "✦", "title": "Describe it", "desc": "Type a sentence about your project. Our engine reads intent, picks an archetype, and structures every part."},
    {"icon": "◈", "title": "Read, don't scroll", "desc": "Every output is a document — table of contents on the left, content on the right. Typeset for reading."},
    {"icon": "▣", "title": "One-click publish", "desc": "Hit publish. Your document goes live on a free subdomain. Custom domain? That's a click away."},
    {"icon": "◉", "title": "Deterministic", "desc": "Same brief, same layout, forever. No randomness bleed. Your document is reproducible and version-controlled."},
    {"icon": "⬡", "title": "Three moods", "desc": "Gallery, editorial, or zine. Each mood brings its own typography, spacing, and visual rhythm."},
    {"icon": "◇", "title": "Own it fully", "desc": "Export anytime. One HTML file, zero dependencies. Your document, your rules."},
]

# ═══════════════════════════════════════════════════════════════════════════════
# COMPONENTS
# ═══════════════════════════════════════════════════════════════════════════════

def nav(public: bool = False):
    """Site navigation."""
    return Nav(
        Div(
            A(
                Span("F", cls="nav-logo__mark"),
                "fast-html",
                href="/",
                cls="nav-logo",
            ),
            Div(
                A("Features", href="/#features"),
                A("Showcase", href="/#showcase"),
                A("Pricing", href="/#pricing"),
                cls="nav-links",
            ) if public else None,
            Div(
                A("Log in", href="/login", cls="btn btn--ghost btn--sm"),
                A("Get started", href="/signup", cls="btn btn--primary btn--sm"),
                cls="nav-actions",
            ) if public else None,
            cls="container nav-inner",
        ),
        cls="nav",
    )


def footer():
    """Site footer."""
    return Footer(
        Div(
            Div(
                A(
                    Span("F", cls="nav-logo__mark"),
                    "fast-html",
                    href="/",
                    cls="nav-logo",
                ),
                P("Type a brief. Get a designed site.", cls="text-dim", style="margin-top:var(--space-2);font-size:0.8125rem;"),
            ),
            Div(
                A("Twitter", href="#"),
                A("GitHub", href="#"),
                A("Discord", href="#"),
                A("Changelog", href="#"),
                cls="footer__links",
            ),
            cls="container footer__inner",
        ),
        cls="footer",
    )


def demo_preview():
    """Hero demo — a document-style site preview."""
    return Div(
        Div(
            Div(
                Span(cls="demo__chrome-dot"),
                Span(cls="demo__chrome-dot"),
                Span(cls="demo__chrome-dot"),
                Span("roastly.getfast-html.com", cls="demo__chrome-url"),
                cls="demo__chrome",
            ),
            Div(
                # Document-style mini preview — TOC left, content right
                Div(
                    # TOC
                    Div(
                        Div("Contents", style="font-family:var(--font-mono);font-size:0.6875rem;font-weight:600;text-transform:uppercase;letter-spacing:0.08em;color:#a1a1aa;margin-bottom:1rem;"),
                        Div(
                            Div("00 Introduction", style="font-size:0.8125rem;color:#6366f1;padding:0.25rem 0;border-left:2px solid #6366f1;padding-left:0.75rem;margin-bottom:0.25rem;"),
                            Div("01 Field notes", style="font-size:0.8125rem;color:#52525b;padding:0.25rem 0;padding-left:0.75rem;margin-bottom:0.25rem;"),
                            Div("02 The process", style="font-size:0.8125rem;color:#52525b;padding:0.25rem 0;padding-left:0.75rem;margin-bottom:0.25rem;"),
                            Div("03 Sourcing", style="font-size:0.8125rem;color:#52525b;padding:0.25rem 0;padding-left:0.75rem;margin-bottom:0.25rem;"),
                            Div("04 Your rhythm", style="font-size:0.8125rem;color:#52525b;padding:0.25rem 0;padding-left:0.75rem;"),
                            style="display:flex;flex-direction:column;gap:0.125rem;",
                        ),
                        style="width:180px;padding:1.5rem 1rem;border-right:1px solid #e4e4e7;background:#f4f4f5;height:100%;position:sticky;top:0;",
                    ),
                    # Content
                    Div(
                        Div(
                            H1("Roastly", style="font-family:Georgia,serif;font-size:2rem;margin-bottom:0.5rem;color:#18181b;"),
                            P("Exceptional coffee, roasted to your door. We source the world's best beans and deliver them fresh.", style="font-size:0.9375rem;color:#52525b;margin-bottom:1.5rem;"),
                            Div(
                                Span("editorial", style="font-family:var(--font-mono);font-size:0.6875rem;color:#a1a1aa;text-transform:uppercase;letter-spacing:0.05em;"),
                                Span(" · ", style="color:#a1a1aa;"),
                                Span("4 parts", style="font-family:var(--font-mono);font-size:0.6875rem;color:#a1a1aa;text-transform:uppercase;letter-spacing:0.05em;"),
                                style="margin-bottom:2rem;",
                            ),
                            Div(
                                Div("01", style="font-family:var(--font-mono);font-size:0.6875rem;color:#6366f1;font-weight:600;margin-bottom:0.25rem;"),
                                H3("Field notes", style="font-family:Georgia,serif;font-size:1.125rem;color:#18181b;margin-bottom:0.5rem;"),
                                P("Every batch is roasted within 48 hours of shipping. The useful version is the one you can change without asking.", style="font-size:0.875rem;color:#52525b;line-height:1.6;"),
                                style="margin-bottom:1.5rem;padding-top:0.5rem;",
                            ),
                            Div(
                                Div("02", style="font-family:var(--font-mono);font-size:0.6875rem;color:#6366f1;font-weight:600;margin-bottom:0.25rem;"),
                                H3("The process", style="font-family:Georgia,serif;font-size:1.125rem;color:#18181b;margin-bottom:0.5rem;"),
                                P("Direct trade with 14 farms across 6 countries. Precision is a direction, not a place you arrive at.", style="font-size:0.875rem;color:#52525b;line-height:1.6;"),
                                style="padding-top:0.5rem;",
                            ),
                            style="padding:2rem;flex:1;",
                        ),
                    ),
                    style="display:grid;grid-template-columns:180px 1fr;min-height:380px;background:white;",
                ),
                cls="demo__content",
            ),
            cls="demo__window",
        ),
        cls="demo",
    )


def showcase_card(site: dict):
    """A single showcase card with document-style preview."""
    theme = site["theme"]
    is_serif = theme.get("font") == "serif"
    display_font = "'Playfair Display',Georgia,serif" if is_serif else "'Inter',sans-serif"
    return Article(
        Div(
            # Mini document-style preview: TOC left, content right
            Div(
                # TOC sidebar
                Div(
                    Div("Contents", style="font-family:var(--font-mono);font-size:0.625rem;font-weight:600;text-transform:uppercase;letter-spacing:0.08em;color:#a1a1aa;margin-bottom:0.625rem;"),
                    *[Div(f"{i:02d} Section", style=f"font-size:0.6875rem;color:{'#6366f1' if i == 0 else '#71717a'};padding:0.125rem 0;border-left:2px solid {'#6366f1' if i == 0 else 'transparent'};padding-left:0.5rem;margin-bottom:0.125rem;") for i in range(4)],
                    style=f"width:100px;padding:1rem 0.625rem;border-right:1px solid #e4e4e7;background:#f4f4f5;",
                ),
                # Content
                Div(
                    Div(
                        H1(site["name"], style=f"font-family:{display_font};font-size:1.5rem;margin-bottom:0.25rem;color:{theme['fg']};"),
                        P(site["type"], style="font-size:0.6875rem;color:#71717a;margin-bottom:0.75rem;"),
                        Div(
                            Div("01", style="font-family:var(--font-mono);font-size:0.625rem;color:#6366f1;font-weight:600;margin-bottom:0.125rem;"),
                            H3("First section", style=f"font-family:{display_font};font-size:0.8125rem;color:{theme['fg']};margin-bottom:0.25rem;"),
                            P("Preview of the document structure.", style="font-size:0.6875rem;color:#71717a;line-height:1.5;"),
                            style="margin-bottom:0.625rem;",
                        ),
                        Div(
                            Div("02", style="font-family:var(--font-mono);font-size:0.625rem;color:#6366f1;font-weight:600;margin-bottom:0.125rem;"),
                            H3("Second section", style=f"font-family:{display_font};font-size:0.8125rem;color:{theme['fg']};margin-bottom:0.25rem;"),
                            P("Readable, structured, designed.", style="font-size:0.6875rem;color:#71717a;line-height:1.5;"),
                        ),
                        style=f"padding:1rem;flex:1;background:{theme['bg']};",
                    ),
                ),
                style=f"display:grid;grid-template-columns:100px 1fr;aspect-ratio:16/10;background:{theme['bg']};",
            ),
            Span(site["status"], cls="showcase-card__tag"),
            cls="showcase-card__preview",
        ),
        Div(
            H3(site["name"]),
            P(site["type"]),
            cls="showcase-card__info",
        ),
        cls="showcase-card",
    )


def site_card(site: dict):
    """Dashboard site card with document-style preview."""
    theme = site["theme"]
    status_class = "site-card__status--live" if site["status"] == "live" else "site-card__status--draft"
    accent = theme.get("accent", "#6366f1")
    bg = theme.get("bg", "#fafafa")
    return Article(
        Div(
            # Mini document preview: TOC left, content right
            Div(
                # TOC
                Div(
                    *[Div(f"{i:02d}", style=f"font-family:var(--font-mono);font-size:0.625rem;color:{accent if i == 0 else '#a1a1aa'};padding:0.125rem 0;") for i in range(4)],
                    style="width:40px;padding:0.625rem 0.5rem;border-right:1px solid #e4e4e7;background:#f4f4f5;display:flex;flex-direction:column;gap:0.375rem;",
                ),
                # Content
                Div(
                    Div(
                        Span(site["name"][0], style=f"font-size:1.25rem;font-weight:700;color:{accent};"),
                        style="width:36px;height:36px;border-radius:8px;background:#f4f4f5;display:grid;place-items:center;margin:0 auto;",
                    ),
                    style=f"flex:1;padding:0.75rem;display:flex;align-items:center;justify-content:center;background:{bg};",
                ),
                style="display:grid;grid-template-columns:40px 1fr;aspect-ratio:16/10;",
            ),
            cls="site-card__preview",
        ),
        Div(
            H3(site["name"]),
            P(site["url"], cls="site-card__url"),
            Div(site["status"], cls=f"site-card__status {status_class}"),
            cls="site-card__body",
        ),
        cls="site-card",
    )


# ═══════════════════════════════════════════════════════════════════════════════
# ROUTES — PUBLIC
# ═══════════════════════════════════════════════════════════════════════════════

@rt("/")
def get():
    """Landing page."""
    return (
        Title("FastHTML — Type a brief. Get a designed site."),
        nav(public=True),
        Main(
            # Hero
            Section(
                Div(
                    Span("✦ Generative layout engine", cls="hero__eyebrow"),
                    H1(
                        Span("Type a brief.", cls="text-gradient"),
                        Br(),
                        Span("Get a designed site.", cls="text-gradient-accent"),
                        cls="hero__title",
                    ),
                    P("Describe your project in one sentence. Our engine generates a complete document — structured, typeset, and hosted live on your own subdomain. Meant to be read, not scrolled.", cls="hero__subtitle"),
                    Div(
                        A("Start building →", href="/signup", cls="btn btn--primary btn--lg"),
                        A("View showcase", href="#showcase", cls="btn btn--secondary btn--lg"),
                        cls="hero__actions",
                    ),
                    Div(
                        Div(
                            Span(style="background:linear-gradient(135deg,#6366f1,#a78bfa)"),
                            Span(style="background:linear-gradient(135deg,#a78bfa,#ec4899)"),
                            Span(style="background:linear-gradient(135deg,#ec4899,#f43f5e)"),
                            Span(style="background:linear-gradient(135deg,#f43f5e,#6366f1)"),
                            cls="hero__proof-avatars",
                        ),
                        Span("2,400+ sites generated this month", cls="text-dim"),
                        cls="hero__proof",
                    ),
                    cls="container hero",
                ),
            ),

            # Demo
            Section(
                demo_preview(),
                cls="container-wide",
                style="margin-bottom:var(--space-24);",
            ),

            # Features
            Section(
                Div(
                    H2("Everything you need", style="text-align:center;margin-bottom:0.5rem;"),
                    P("From brief to live site in under sixty seconds.", style="text-align:center;margin-bottom:var(--space-12);"),
                    Div(
                        *[
                            Div(
                                Span(f["icon"], cls="feature-card__icon"),
                                H3(f["title"]),
                                P(f["desc"]),
                                cls="feature-card",
                            )
                            for f in FEATURES
                        ],
                        cls="features__grid",
                    ),
                    cls="container",
                ),
                id="features",
                cls="features",
            ),

            # Showcase
            Section(
                Div(
                    Div(
                        H2("Made with fast-html", cls="showcase__header"),
                        P("Every document below was generated from a single sentence. Structured to be read.", style="text-align:center;color:var(--fg-dim);margin-top:0.5rem;"),
                    ),
                    Div(
                        *[showcase_card(s) for s in SITES],
                        cls="showcase__grid",
                    ),
                    cls="container",
                ),
                id="showcase",
                cls="showcase",
            ),

            # Pricing
            Section(
                Div(
                    H2("Simple pricing", style="text-align:center;margin-bottom:0.5rem;"),
                    P("Start free. Upgrade when you're ready to go live.", style="text-align:center;margin-bottom:var(--space-12);"),
                    Div(
                        Div(
                            H3("Starter"),
                            P("Perfect for trying things out.", cls="text-dim", style="margin-bottom:var(--space-2);"),
                            Div(
                                Span("$0", cls="price-card__amount"),
                                Span("forever", cls="price-card__period"),
                            ),
                            Ul(
                                Li("3 sites"),
                                Li("Free subdomain"),
                                Li("All layout archetypes"),
                                Li("Export to HTML"),
                                cls="price-card__features",
                            ),
                            A("Get started", href="/signup", cls="btn btn--secondary", style="width:100%;"),
                            cls="price-card",
                        ),
                        Div(
                            H3("Pro"),
                            P("For serious projects.", cls="text-dim", style="margin-bottom:var(--space-2);"),
                            Div(
                                Span("$29", cls="price-card__amount"),
                                Span("/month", cls="price-card__period"),
                            ),
                            Ul(
                                Li("Unlimited sites"),
                                Li("Custom domain"),
                                Li("Remove branding"),
                                Li("Priority support"),
                                Li("Version history"),
                                cls="price-card__features",
                            ),
                            A("Start free trial", href="/signup", cls="btn btn--primary", style="width:100%;"),
                            cls="price-card price-card--featured",
                        ),
                        cls="pricing__grid",
                    ),
                    cls="container",
                ),
                id="pricing",
                cls="pricing",
            ),

            # CTA
            Section(
                Div(
                    Div(
                        H2("Ready to build?", style="margin-bottom:var(--space-3);"),
                        P("Join 2,400+ creators who shipped their site in under a minute.", style="margin-bottom:var(--space-6);"),
                        A("Start building →", href="/signup", cls="btn btn--primary btn--lg"),
                        cls="cta__box",
                    ),
                    cls="container",
                ),
                cls="cta",
            ),
        ),
        footer(),
    )


# ═══════════════════════════════════════════════════════════════════════════════
# ROUTES — AUTH
# ═══════════════════════════════════════════════════════════════════════════════

@rt("/login")
def get():
    """Login page."""
    return (
        Title("Log in — FastHTML"),
        Div(
            # Brand panel
            Div(
                Div(
                    A(
                        Span("F", cls="nav-logo__mark"),
                        "fast-html",
                        href="/",
                        cls="nav-logo",
                        style="font-size:1.25rem;",
                    ),
                    Div(
                        H1("Welcome back", style="font-size:2rem;margin-bottom:var(--space-3);"),
                        P("Log in to manage your sites.", cls="text-muted", style="margin-bottom:var(--space-8);"),
                        Blockquote(
                            '"I described my portfolio in one sentence and had a live site in 30 seconds. Unreal."',
                            style="border-left:2px solid var(--accent);padding-left:var(--space-4);color:var(--fg-muted);font-style:italic;",
                        ),
                        style="margin-top:var(--space-16);",
                    ),
                ),
                Div(
                    P("© 2026 FastHTML. All rights reserved.", cls="text-dim", style="font-size:0.75rem;"),
                ),
                cls="auth__brand",
            ),
            # Form panel
            Div(
                H1("Log in"),
                P("Enter your email to continue."),
                Form(
                    Div(
                        Label("Email", _for="email"),
                        Input(type="email", name="email", placeholder="you@example.com", required=True),
                        cls="field",
                    ),
                    Div(
                        Label("Password", _for="password"),
                        Input(type="password", name="password", placeholder="••••••••", required=True),
                        cls="field",
                    ),
                    Button("Log in", type="submit", cls="btn btn--primary", style="width:100%;"),
                    method="post",
                    action="/login",
                ),
                Div(
                    P("Don't have an account? ", A("Sign up", href="/signup"), style="text-align:center;margin-top:var(--space-6);font-size:0.875rem;"),
                ),
                cls="auth__form",
            ),
            cls="auth",
        ),
    )


@rt("/login")
def post(email: str, password: str):
    """Handle login — redirects to dashboard (mock)."""
    return Response(headers={"HX-Redirect": "/dashboard"})


@rt("/signup")
def get():
    """Signup page."""
    return (
        Title("Sign up — FastHTML"),
        Div(
            # Brand panel
            Div(
                Div(
                    A(
                        Span("F", cls="nav-logo__mark"),
                        "fast-html",
                        href="/",
                        cls="nav-logo",
                        style="font-size:1.25rem;",
                    ),
                    Div(
                        H1("Ship in seconds", style="font-size:2rem;margin-bottom:var(--space-3);"),
                        P("The fastest way from idea to live site.", cls="text-muted", style="margin-bottom:var(--space-8);"),
                        Div(
                            Div(
                                Span("✦", style="color:var(--accent);"),
                                Span("No credit card required"),
                                style="display:flex;align-items:center;gap:var(--space-2);font-size:0.875rem;color:var(--fg-muted);",
                            ),
                            Div(
                                Span("✦", style="color:var(--accent);"),
                                Span("Free subdomain included"),
                                style="display:flex;align-items:center;gap:var(--space-2);font-size:0.875rem;color:var(--fg-muted);",
                            ),
                            Div(
                                Span("✦", style="color:var(--accent);"),
                                Span("Cancel anytime"),
                                style="display:flex;align-items:center;gap:var(--space-2);font-size:0.875rem;color:var(--fg-muted);",
                            ),
                            style="display:flex;flex-direction:column;gap:var(--space-3);",
                        ),
                        style="margin-top:var(--space-16);",
                    ),
                ),
                Div(
                    P("© 2026 FastHTML. All rights reserved.", cls="text-dim", style="font-size:0.75rem;"),
                ),
                cls="auth__brand",
            ),
            # Form panel
            Div(
                H1("Create your account"),
                P("Start generating sites in under a minute."),
                Form(
                    Div(
                        Label("Email", _for="email"),
                        Input(type="email", name="email", placeholder="you@example.com", required=True),
                        cls="field",
                    ),
                    Div(
                        Label("Password", _for="password"),
                        Input(type="password", name="password", placeholder="Min 8 characters", required=True),
                        cls="field",
                    ),
                    Button("Create account", type="submit", cls="btn btn--primary", style="width:100%;"),
                    method="post",
                    action="/signup",
                ),
                Div(
                    P("Already have an account? ", A("Log in", href="/login"), style="text-align:center;margin-top:var(--space-6);font-size:0.875rem;"),
                ),
                cls="auth__form",
            ),
            cls="auth",
        ),
    )


@rt("/signup")
def post(email: str, password: str):
    """Handle signup — redirects to generator (mock)."""
    return Response(headers={"HX-Redirect": "/generate"})


# ═══════════════════════════════════════════════════════════════════════════════
# ROUTES — APP (authenticated)
# ═══════════════════════════════════════════════════════════════════════════════

@rt("/dashboard")
def get():
    """Dashboard — list of user sites."""
    return (
        Title("Dashboard — FastHTML"),
        nav(),
        Main(
            Div(
                Div(
                    H1("Your sites"),
                    P("Manage and create new sites.", cls="text-muted"),
                    cls="dashboard__header",
                ),
                Div(
                    # New site card
                    A(
                        Div(
                            Div(
                                Span("+", style="font-size:2rem;color:var(--fg-dim);"),
                                style="height:100%;display:flex;align-items:center;justify-content:center;",
                            ),
                            cls="site-card__preview",
                            style="border:2px dashed var(--border);",
                        ),
                        Div(
                            H3("Create new site"),
                            P("Start from a brief", cls="text-dim", style="font-size:0.8125rem;"),
                            cls="site-card__body",
                        ),
                        href="/generate",
                        cls="site-card",
                        style="display:block;",
                    ),
                    *[site_card(s) for s in SITES],
                    cls="dashboard__grid",
                ),
                cls="container dashboard",
            ),
        ),
    )


@rt("/generate")
def get():
    """Generator — brief input + live preview."""
    # Generate a default site so the preview isn't empty on first load
    default_gen = generate_site("a landing page for a coffee subscription called Roastly")
    default_preview = render_document_site(default_gen)
    return (
        Title("Generate — FastHTML"),
        nav(),
        Main(
            Div(
                # Left panel — form
                Div(
                    H2("Create a site"),
                    P("Describe what you're building. Our engine does the rest.", cls="text-muted"),
                    # Steps
                    Div(
                        Div(
                            Span("1", cls="step__num"),
                            Span("Describe your site"),
                            cls="step step--active",
                        ),
                        Div(
                            Span("2", cls="step__num"),
                            Span("Pick a mood"),
                            cls="step",
                        ),
                        Div(
                            Span("3", cls="step__num"),
                            Span("Publish"),
                            cls="step",
                        ),
                        cls="steps",
                    ),
                    # Form
                    Form(
                        Div(
                            Label("What are you building?", _for="brief"),
                            Textarea(
                                name="brief",
                                placeholder='e.g. "a landing page for a coffee subscription called Roastly"',
                                required=True,
                                rows=4,
                            ),
                            cls="field",
                        ),
                        Div(
                            Label("Category", _for="category"),
                            Select(
                                Option("Select a category", value=""),
                                Option("Landing page", value="landing"),
                                Option("Portfolio", value="portfolio"),
                                Option("Blog / Editorial", value="blog"),
                                Option("Product / SaaS", value="product"),
                                Option("Event", value="event"),
                                Option("Personal", value="personal"),
                                name="category",
                            ),
                            cls="field",
                        ),
                        Button("Generate site →", type="submit", cls="btn btn--primary", style="width:100%;"),
                        method="post",
                        action="/generate",
                        hx_post="/generate",
                        hx_target="#preview-frame",
                        hx_swap="srcdoc",
                        cls="generator__form",
                    ),
                    cls="generator__panel",
                ),
                # Right panel — preview
                Div(
                    Div(
                        Span("Live preview", cls="text-mono", style="color:var(--fg-dim);"),
                        Div(
                            A("Export", href="#", cls="btn btn--ghost btn--sm"),
                            A("Publish →", href="#", cls="btn btn--primary btn--sm"),
                            style="display:flex;gap:var(--space-2);",
                        ),
                        cls="generator__preview-bar",
                    ),
                    Iframe(
                        srcdoc=default_preview,
                        cls="generator__preview-frame",
                        id="preview-frame",
                    ),
                    cls="generator__preview",
                ),
                cls="generator__layout",
            ),
            cls="generator",
        ),
    )


@rt("/generate")
def post(brief: str, category: str = ""):
    """Generate a site from the brief using the valoric kernel."""
    gen = generate_site(brief)
    return render_document_site(gen)


@rt("/site/{site_id}")
def get(site_id: str):
    """Published site view — the 'your site is live' moment."""
    site = next((s for s in SITES if s["id"] == site_id), SITES[0])
    gen = generate_site(site["brief"])
    doc_html = render_document_site(gen)
    return (
        Title(f"{site['name']} — FastHTML"),
        # Published bar
        Div(
            Div(
                A(
                    Span("F", cls="nav-logo__mark", style="width:24px;height:24px;font-size:0.75rem;"),
                    "fast-html",
                    href="/",
                    cls="nav-logo",
                    style="font-size:1rem;color:var(--fg);",
                ),
                Div(
                    Span("● Live", cls="published__badge"),
                    style="display:flex;align-items:center;gap:var(--space-4);",
                ),
                Div(
                    A("Edit site", href="/generate", cls="btn btn--ghost btn--sm"),
                    A("Share", href="#", cls="btn btn--primary btn--sm"),
                    style="display:flex;gap:var(--space-2);",
                ),
                cls="published__bar-inner",
            ),
            cls="published__bar",
        ),
        # The actual published site — full bleed document
        Div(
            NotStr(doc_html),
            cls="published",
        ),
    )


# ═══════════════════════════════════════════════════════════════════════════════
# MODULE-LEVEL GENERATED DEMO — created at import time
# ═══════════════════════════════════════════════════════════════════════════════

DEMO_SITE = generate_site("a landing page for a coffee subscription called Roastly")
DEMO_HTML = render_document_site(DEMO_SITE)


# ═══════════════════════════════════════════════════════════════════════════════
# CLI
# ═══════════════════════════════════════════════════════════════════════════════

def serve(*, port: int = 8080) -> None:
    """Start the dev server."""
    import uvicorn
    print(f"\n  FastHTML One Page Love → http://localhost:{port}\n")
    uvicorn.run(app, host="127.0.0.1", port=port, log_level="warning")


if __name__ == "__main__":
    serve()
