#!/usr/bin/env python3
"""Localhost real-time web TOC for Task Force Null (stdlib only)."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import queue
import signal
import subprocess
import sys
import threading
import time
import webbrowser
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import toc_actions  # noqa: E402
import toc_chat  # noqa: E402
import toc_config  # noqa: E402
import toc_lib  # noqa: E402

ALLOWED_GET = {"/", "/api/state", "/api/chat", "/api/telemetry", "/events", "/api/cost", "/api/toggles"}
BOARD_MOVE_PATH = "/api/board/move"
TOGGLE_PATH = "/api/toggles"
COST_PATH = "/api/cost"

DASHBOARD_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"/>
<meta name="theme-color" content="#0b6e4f"/>
<title>Task Force Null TOC</title>
<!-- TFN_TOC_WEB_ENHANCED -->
<style>
:root {
  --bg: #f4f6f8;
  --panel: #ffffff;
  --text: #1a1f26;
  --muted: #5c6773;
  --accent: #0b6e4f;
  --accent-hover: #095a41;
  --border: #d8dee4;
  --pill-ok: #0b6e4f;
  --pill-warn: #b58105;
  --pill-danger: #c53030;
  --todo: #5c6773;
  --doing: #1565c0;
  --done: #2e7d32;
  --header-h: 64px;
  --radius: 8px;
  --shadow: 0 1px 3px rgba(0,0,0,0.08), 0 1px 2px rgba(0,0,0,0.06);
  --shadow-lg: 0 4px 6px rgba(0,0,0,0.07), 0 2px 4px rgba(0,0,0,0.06);
  --transition: 150ms ease;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #0d1117;
    --panel: #161b22;
    --text: #e6edf3;
    --muted: #8b949e;
    --accent: #3fb950;
    --accent-hover: #2ea043;
    --border: #30363d;
  }
}
[data-theme="dark"] {
  --bg: #0d1117; --panel: #161b22; --text: #e6edf3;
  --muted: #8b949e; --accent: #3fb950; --accent-hover: #2ea043;
  --border: #30363d;
}
[data-theme="light"] {
  --bg: #f4f6f8; --panel: #ffffff; --text: #1a1f26;
  --muted: #5c6773; --accent: #0b6e4f; --accent-hover: #095a41;
  --border: #d8dee4;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { height: 100%; }
body {
  font-family: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", sans-serif;
  background: var(--bg); color: var(--text);
  line-height: 1.5; font-size: 14px;
  -webkit-font-smoothing: antialiased;
  overflow-x: hidden;
}

/* Layout */
.app-shell { display: grid; grid-template-rows: var(--header-h) 1fr; height: 100vh; }
header {
  position: sticky; top: 0; z-index: 100;
  background: var(--panel); border-bottom: 1px solid var(--border);
  height: var(--header-h);
  display: flex; align-items: center; justify-content: space-between;
  padding: 0 16px; gap: 12px;
}
@media (min-width: 768px) { header { padding: 0 24px; } }
.hdr-left { display: flex; align-items: center; gap: 12px; flex: 1; min-width: 0; }
.hdr-right { display: flex; align-items: center; gap: 8px; flex-shrink: 0; }
h1 { margin: 0; font-size: 0.85rem; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: var(--text); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.meta { color: var(--muted); font-size: 0.75rem; white-space: nowrap; }
.status-strip { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 4px; }
.badge {
  padding: 2px 8px; border-radius: 4px; border: 1px solid var(--border);
  font-size: 0.7rem; font-weight: 500; background: var(--bg);
  color: var(--muted); text-transform: uppercase; letter-spacing: 0.02em;
}
.badge.ok { border-color: var(--pill-ok); color: var(--pill-ok); }
.badge.warn { border-color: var(--pill-warn); color: var(--pill-warn); }
.badge.danger { border-color: var(--pill-danger); color: var(--pill-danger); }
.pill {
  padding: 2px 10px; border-radius: 999px; font-size: 0.7rem;
  font-weight: 600; color: #fff;
}
.pill-live { background: var(--pill-ok); }
.pill-recon { background: var(--pill-warn); }
.pill-off { background: var(--muted); }

/* Buttons */
.btn {
  border: 1px solid var(--border); background: var(--bg); color: var(--text);
  padding: 6px 12px; border-radius: 6px; cursor: pointer; font-size: 0.75rem;
  font-weight: 500; transition: all var(--transition);
  display: inline-flex; align-items: center; gap: 6px;
}
.btn:hover { background: var(--border); }
.btn:active { transform: scale(0.98); }
.btn.primary { background: var(--accent); border-color: var(--accent); color: #fff; }
.btn.primary:hover { background: var(--accent-hover); border-color: var(--accent-hover); }
.btn.sm { padding: 4px 8px; font-size: 0.7rem; }
.btn.icon { padding: 6px; }
.btn:disabled { opacity: 0.5; cursor: not-allowed; }
.toggle-group { display: inline-flex; border: 1px solid var(--border); border-radius: 6px; overflow: hidden; }
.toggle-group .btn { border-radius: 0; border-right: 1px solid var(--border); }
.toggle-group .btn:last-child { border-right: none; }
.toggle-group .btn.active { background: var(--accent); border-color: var(--accent); color: #fff; }

/* Mobile drawer */
.drawer-toggle { display: flex; align-items: center; justify-content: center; width: 36px; height: 36px; border-radius: 8px; background: var(--bg); border: 1px solid var(--border); }
@media (min-width: 768px) { .drawer-toggle { display: none; } }
.drawer {
  position: fixed; top: var(--header-h); right: 0; bottom: 0; width: 280px; max-width: 85vw;
  background: var(--panel); border-left: 1px solid var(--border);
  transform: translateX(100%); transition: transform 200ms ease;
  z-index: 50; overflow-y: auto; padding: 16px;
}
.drawer.open { transform: translateX(0); }
.drawer-overlay {
  position: fixed; inset: 0; background: rgba(0,0,0,0.3); z-index: 40;
  opacity: 0; visibility: hidden; transition: all 200ms ease;
}
.drawer-overlay.open { opacity: 1; visibility: visible; }

/* Main content */
main {
  padding: 16px; max-width: 1400px; margin: 0 auto;
  display: grid; gap: 16px; width: 100%;
}
@media (min-width: 768px) { main { padding: 20px 24px; } }
@media (min-width: 1024px) { main { grid-template-columns: 1fr 1fr; } }
@media (min-width: 1280px) { main { grid-template-columns: 1.5fr 1fr 1fr; } }

/* Panels */
.panel {
  background: var(--panel); border: 1px solid var(--border); border-radius: var(--radius);
  box-shadow: var(--shadow); padding: 16px;
}
@media (min-width: 768px) { .panel { padding: 20px; } }
.panel-header { display: flex; align-items: center; justify-content: space-between; margin-bottom: 12px; }
.panel h2 { margin: 0; font-size: 0.7rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em; color: var(--muted); }
.panel-actions { display: flex; gap: 6px; }

.span-2 { grid-column: 1 / -1; }
@media (min-width: 1024px) { .span-2 { grid-column: 1 / 3; } }
@media (min-width: 1280px) { .span-2 { grid-column: 1 / 2; } }
.span-3 { grid-column: 1 / -1; }

/* Mission cards */
.missions-grid { display: grid; gap: 12px; }
@media (min-width: 640px) { .missions-grid { grid-template-columns: repeat(2, 1fr); } }
@media (min-width: 1024px) { .missions-grid { grid-template-columns: 1fr; } }
.mission-card {
  border: 1px solid var(--border); border-radius: var(--radius);
  padding: 14px; background: var(--bg); transition: all var(--transition);
}
.mission-card:hover { box-shadow: var(--shadow-lg); border-color: var(--accent); }
.mission-header { display: flex; align-items: flex-start; justify-content: space-between; gap: 12px; margin-bottom: 10px; }
.mission-title { font-size: 0.9rem; font-weight: 600; color: var(--text); word-break: break-word; }
.mission-meta { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
.mission-progress { height: 6px; background: var(--border); border-radius: 3px; overflow: hidden; margin: 8px 0; }
.mission-progress > span { display: block; height: 100%; background: var(--accent); transition: width 300ms ease; }
.mission-objective { color: var(--muted); font-size: 0.8rem; margin-bottom: 10px; line-height: 1.4; }
.kanban-mini { display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; }
.kanban-col { min-width: 0; }
.kanban-col h4 { margin: 0 0 4px; font-size: 0.6rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; }
.task-chip {
  font-size: 0.7rem; padding: 4px 6px; border-radius: 4px;
  border: 1px solid var(--border); margin-bottom: 4px; background: var(--panel);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.task-chip .owner { color: var(--muted); font-size: 0.65rem; margin-left: 4px; }
.status-todo { border-left-color: var(--todo); }
.status-doing { border-left-color: var(--doing); }
.status-done { border-left-color: var(--done); }

/* Cost panel */
.cost-summary { display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; }
@media (min-width: 480px) { .cost-summary { grid-template-columns: repeat(4, 1fr); } }
.cost-item { text-align: center; padding: 12px; background: var(--bg); border-radius: var(--radius); border: 1px solid var(--border); }
.cost-value { font-size: 1.25rem; font-weight: 700; color: var(--text); line-height: 1.2; }
.cost-label { font-size: 0.65rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; margin-top: 4px; }
.cost-trend { font-size: 0.7rem; margin-top: 4px; }
.cost-trend.up { color: var(--pill-danger); }
.cost-trend.down { color: var(--pill-ok); }
.budget-bar { height: 4px; background: var(--border); border-radius: 2px; margin-top: 8px; overflow: hidden; }
.budget-bar > span { display: block; height: 100%; background: var(--accent); transition: width 300ms ease; }
.budget-bar.warning > span { background: var(--pill-warn); }
.budget-bar.danger > span { background: var(--pill-danger); }

/* Toggles panel */
.toggles-grid { display: grid; gap: 12px; }
.toggle-card {
  background: var(--bg); border: 1px solid var(--border); border-radius: var(--radius);
  padding: 14px;
}
.toggle-row { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
.toggle-info { flex: 1; min-width: 0; }
.toggle-label { font-weight: 600; font-size: 0.8rem; }
.toggle-desc { font-size: 0.7rem; color: var(--muted); margin-top: 2px; }
.toggle-switch { position: relative; width: 44px; height: 26px; flex-shrink: 0; }
.toggle-switch input { opacity: 0; width: 0; height: 0; }
.toggle-slider {
  position: absolute; cursor: pointer; inset: 0;
  background: var(--border); border-radius: 26px; transition: var(--transition);
}
.toggle-slider:before {
  position: absolute; content: ""; height: 20px; width: 20px;
  left: 3px; bottom: 3px; background: white; border-radius: 50%;
  transition: var(--transition); box-shadow: 0 1px 3px rgba(0,0,0,0.2);
}
.toggle-switch input:checked + .toggle-slider { background: var(--accent); }
.toggle-switch input:checked + .toggle-slider:before { transform: translateX(18px); }
.toggle-switch input:disabled + .toggle-slider { opacity: 0.5; cursor: not-allowed; }
.pushback-badge {
  display: inline-flex; align-items: center; gap: 4px;
  padding: 2px 8px; border-radius: 4px; font-size: 0.65rem; font-weight: 600;
}
.pushback-active { background: #fef3c7; color: #92400e; border: 1px solid #fcd34d; }
.pushback-ready { background: #dcfce7; color: #166534; border: 1px solid #86efac; }
.pushback-none { background: var(--bg); color: var(--muted); border: 1px solid var(--border); }

/* Roster */
.roster { display: grid; gap: 10px; }
.op-card {
  border-left: 3px solid var(--accent); padding: 10px 12px;
  background: var(--bg); border-radius: 0 var(--radius) var(--radius) 0;
  border: 1px solid var(--border); border-left-width: 3px;
}
.op-header { display: flex; align-items: center; justify-content: space-between; margin-bottom: 6px; }
.op-id { font-weight: 600; font-size: 0.8rem; }
.op-title { font-size: 0.7rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; }
.op-workload { display: flex; flex-wrap: wrap; gap: 4px; }
.workload-chip {
  font-size: 0.65rem; padding: 2px 6px; border-radius: 3px;
  background: var(--panel); border: 1px solid var(--border); color: var(--muted);
}
.workload-chip.high { background: #fef2f2; color: #c53030; border-color: #fecaca; }
.workload-chip.med { background: #fffbeb; color: #b58105; border-color: #fcd34d; }
.workload-chip.low { background: #f0fdf4; color: #166534; border-color: #86efac; }

/* Logs */
.tabs { display: flex; gap: 4px; flex-wrap: wrap; margin-bottom: 10px; }
.tab {
  padding: 6px 12px; border: 1px solid var(--border); border-radius: 6px;
  cursor: pointer; font-size: 0.7rem; background: var(--bg); color: var(--text);
  transition: var(--transition);
}
.tab:hover { background: var(--border); }
.tab.active { border-color: var(--accent); color: var(--accent); background: var(--panel); }
.log-box {
  font-family: ui-monospace, SFMono-Regular, Menlo, "Fira Code", monospace;
  font-size: 0.7rem; background: var(--bg); border: 1px solid var(--border);
  border-radius: var(--radius); max-height: 240px; overflow: auto;
  padding: 10px 12px; white-space: pre-wrap; word-break: break-word;
  line-height: 1.5;
}

/* AARs */
.aar-list { display: grid; gap: 8px; }
.aar-card {
  border: 1px solid var(--border); border-radius: var(--radius);
  padding: 12px; background: var(--bg);
}
.aar-header { display: flex; align-items: center; justify-content: space-between; margin-bottom: 6px; }
.aar-mission { font-weight: 600; font-size: 0.75rem; }
.aar-time { font-size: 0.65rem; color: var(--muted); }
.aar-body { font-size: 0.75rem; line-height: 1.5; }
.aar-field { margin-bottom: 4px; }
.aar-field-label { font-weight: 600; color: var(--muted); font-size: 0.65rem; text-transform: uppercase; }
.aar-field-value { margin-top: 2px; }

/* Routing */
.routing-grid { display: grid; gap: 8px; }
.routing-item { padding: 10px; background: var(--bg); border-radius: var(--radius); border: 1px solid var(--border); }
.routing-label { font-size: 0.65rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; margin-bottom: 4px; }
.routing-value { font-family: ui-monospace, monospace; font-size: 0.75rem; }

/* Armory */
.armory-grid { display: grid; gap: 8px; }
.armory-item { display: flex; align-items: center; justify-content: space-between; padding: 10px; background: var(--bg); border-radius: var(--radius); border: 1px solid var(--border); }
.armory-label { font-size: 0.7rem; color: var(--muted); }
.armory-value { font-family: ui-monospace, monospace; font-size: 0.75rem; font-weight: 500; }

/* Empty states */
.empty { text-align: center; padding: 32px 16px; color: var(--muted); font-size: 0.8rem; }
.empty svg { width: 48px; height: 48px; margin-bottom: 12px; opacity: 0.5; }

/* Keyboard shortcuts hint */
.shortcuts-hint { position: fixed; bottom: 16px; right: 16px; opacity: 0.6; transition: opacity var(--transition); z-index: 10; }
.shortcuts-hint:hover { opacity: 1; }
.shortcuts-panel {
  position: fixed; bottom: 56px; right: 16px; background: var(--panel);
  border: 1px solid var(--border); border-radius: var(--radius); padding: 12px 16px;
  box-shadow: var(--shadow-lg); z-index: 20; font-size: 0.7rem; display: none;
}
.shortcuts-panel.open { display: block; }
.shortcuts-panel kbd { background: var(--bg); border: 1px solid var(--border); padding: 2px 6px; border-radius: 4px; font-family: inherit; margin-right: 8px; }
.shortcuts-panel .shortcut-row { display: flex; align-items: center; margin: 4px 0; }

/* Responsive adjustments */
@media (max-width: 767px) {
  header { padding: 0 12px; }
  main { padding: 12px; gap: 12px; }
  .panel { padding: 14px; }
  .kanban-mini { grid-template-columns: 1fr; }
  .cost-summary { grid-template-columns: repeat(2, 1fr); }
}
@media (min-width: 768px) and (max-width: 1023px) {
  .kanban-mini { grid-template-columns: repeat(3, 1fr); }
}
@media (min-width: 1024px) {
  .shortcuts-hint { display: none; }
}
</style>
</head>
<body>
<div class="app-shell" id="tfn-toc-dashboard">
<header>
  <div class="hdr-left">
    <button type="button" class="drawer-toggle" id="drawer-toggle" aria-label="Open menu" aria-expanded="false">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
    </button>
    <h1>Task Force Null TOC</h1>
    <span class="meta" id="utc-clock">UTC --</span>
  </div>
  <div class="hdr-right">
    <span class="pill pill-recon" id="sse-pill">connecting</span>
    <button type="button" class="btn" id="theme-btn" aria-label="Toggle theme" title="Toggle theme (T)">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="5"/><line x1="12" y1="1" x2="12" y2="3"/><line x1="12" y1="21" x2="12" y2="23"/><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"/><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"/><line x1="1" y1="12" x2="3" y2="12"/><line x1="21" y1="12" x2="23" y2="12"/><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"/><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"/></svg>
    </button>
  </div>
</header>
<div class="drawer-overlay" id="drawer-overlay"></div>
<aside class="drawer" id="drawer" role="dialog" aria-label="Navigation">
  <nav style="display:grid;gap:8px;">
    <a href="#" class="btn" data-panel="missions-panel">Active Missions</a>
    <a href="#" class="btn" data-panel="cost-panel">Model Costs</a>
    <a href="#" class="btn" data-panel="toggles-panel">Delegation Toggles</a>
    <a href="#" class="btn" data-panel="roster-panel">Operator Roster</a>
    <a href="#" class="btn" data-panel="logs-panel">Operator Logs</a>
    <a href="#" class="btn" data-panel="aars-panel">Recent AARs</a>
    <a href="#" class="btn" data-panel="routing-panel">Model Routing</a>
    <a href="#" class="btn" data-panel="armory-panel">Armory Status</a>
  </nav>
</aside>
<main id="main-content">
  <section class="panel span-2" id="missions-panel"><div class="panel-header"><h2>Active Missions</h2><div class="panel-actions"><button type="button" class="btn sm" id="refresh-missions">Refresh</button></div></div><div class="missions-grid" id="missions"></div></section>
  <section class="panel" id="cost-panel"><div class="panel-header"><h2>Model Costs</h2><div class="panel-actions"><button type="button" class="btn sm" id="refresh-cost">Refresh</button></div></div><div class="cost-summary" id="cost-summary"></div><div class="budget-bar" id="budget-bar"><span></span></div><p class="muted" style="font-size:0.7rem;margin-top:8px;" id="budget-detail"></p></section>
  <section class="panel" id="toggles-panel"><div class="panel-header"><h2>Delegation Toggles</h2></div><div class="toggles-grid" id="toggles-grid"></div></section>
  <section class="panel" id="roster-panel"><div class="panel-header"><h2>Operator Roster</h2></div><div class="roster" id="roster"></div></section>
  <section class="panel" id="logs-panel"><div class="panel-header"><h2>Operator Logs</h2></div><div class="tabs" id="log-tabs"></div><div class="log-box" id="log-view">No operator log files yet. Logs appear when missions write under missions/*/logs/*.log</div></section>
  <section class="panel" id="aars-panel"><div class="panel-header"><h2>Recent AARs</h2></div><div class="aar-list" id="aars"></div></section>
  <section class="panel" id="routing-panel"><div class="panel-header"><h2>Model Routing</h2></div><div class="routing-grid" id="routing"></div></section>
  <section class="panel" id="armory-panel"><div class="panel-header"><h2>Armory Status</h2></div><div class="armory-grid" id="armory"></div></section>
</main>
</div>
<div class="shortcuts-hint" id="shortcuts-hint" title="Press ? for shortcuts">?</div>
<div class="shortcuts-panel" id="shortcuts-panel" role="dialog" aria-label="Keyboard shortcuts">
  <div style="font-weight:600;margin-bottom:8px;">Keyboard Shortcuts</div>
  <div class="shortcut-row"><kbd>R</kbd><span>Refresh all</span></div>
  <div class="shortcut-row"><kbd>M</kbd><span>Focus missions</span></div>
  <div class="shortcut-row"><kbd>C</kbd><span>Focus costs</span></div>
  <div class="shortcut-row"><kbd>T</kbd><span>Toggle theme</span></div>
  <div class="shortcut-row"><kbd>?</kbd><span>Show this help</span></div>
  <div class="shortcut-row"><kbd>Esc</kbd><span>Close panels</span></div>
</div>
<script>
(function () {
  // ===== State =====
  const pill = document.getElementById('sse-pill');
  const themeBtn = document.getElementById('theme-btn');
  const root = document.documentElement;
  const drawer = document.getElementById('drawer');
  const drawerOverlay = document.getElementById('drawer-overlay');
  const drawerToggle = document.getElementById('drawer-toggle');
  const shortcutsHint = document.getElementById('shortcuts-hint');
  const shortcutsPanel = document.getElementById('shortcuts-panel');
  const logBuffers = {};
  let activeLog = '';
  let sse = null;
  let reconnectTimer = null;

  // ===== Theme =====
  function applyTheme(theme) {
    if (theme === 'light' || theme === 'dark') {
      root.setAttribute('data-theme', theme);
      localStorage.setItem('tfn-toc-theme', theme);
    } else {
      root.removeAttribute('data-theme');
      localStorage.removeItem('tfn-toc-theme');
    }
  }
  const stored = localStorage.getItem('tfn-toc-theme');
  if (stored === 'light' || stored === 'dark') applyTheme(stored);

  themeBtn.addEventListener('click', function () {
    const cur = root.getAttribute('data-theme');
    let next = 'dark';
    if (cur === 'dark') next = 'light';
    else if (cur === 'light') next = '';
    applyTheme(next);
  });

  // ===== Drawer =====
  function closeDrawer() {
    drawer.classList.remove('open');
    drawerOverlay.classList.remove('open');
    drawerToggle.setAttribute('aria-expanded', 'false');
  }
  function openDrawer() {
    drawer.classList.add('open');
    drawerOverlay.classList.add('open');
    drawerToggle.setAttribute('aria-expanded', 'true');
  }
  drawerToggle.addEventListener('click', function () {
    drawer.classList.contains('open') ? closeDrawer() : openDrawer();
  });
  drawerOverlay.addEventListener('click', closeDrawer);
  document.querySelectorAll('#drawer a').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      const panelId = a.dataset.panel;
      const panel = document.getElementById(panelId);
      if (panel) {
        panel.scrollIntoView({ behavior: 'smooth', block: 'start' });
        closeDrawer();
      }
    });
  });

  // ===== Shortcuts =====
  shortcutsHint.addEventListener('click', function () {
    shortcutsPanel.classList.toggle('open');
  });
  document.addEventListener('keydown', function (e) {
    if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA' || e.target.isContentEditable) return;
    switch (e.key.toLowerCase()) {
      case 'r': location.reload(); break;
      case 'm': document.getElementById('missions-panel')?.scrollIntoView({behavior:'smooth'}); break;
      case 'c': document.getElementById('cost-panel')?.scrollIntoView({behavior:'smooth'}); break;
      case 't': themeBtn.click(); break;
      case '?': shortcutsPanel.classList.toggle('open'); break;
      case 'escape': closeDrawer(); shortcutsPanel.classList.remove('open'); break;
    }
  });

  // ===== Clock =====
  function tickClock() {
    const el = document.getElementById('utc-clock');
    const now = new Date();
    el.textContent = 'UTC ' + now.toISOString().replace(/\.\d{3}Z$/, 'Z').replace('T', ' ');
  }
  setInterval(tickClock, 1000);
  tickClock();

  // ===== Rendering =====
  function statusBucket(st) {
    const s = (st || '').toLowerCase();
    if (s === 'done' || s === 'complete' || s === 'closed') return 'done';
    if (s === 'doing' || s === 'in progress' || s === 'active') return 'doing';
    return 'todo';
  }

  function workloadClass(count) {
    if (count >= 5) return 'high';
    if (count >= 3) return 'med';
    return 'low';
  }

  function renderState(data) {
    // Status strip
    const strip = data.status_strip || {};
    const mat = strip.maturity || {};
    const del = strip.delegation || {};
    const pushback = mat.pushback || 'none';
    const pushbackClass = pushback === 'active' ? 'pushback-active' : pushback === 'ready' ? 'pushback-ready' : 'pushback-none';
    const pushbackText = pushback === 'active' ? 'PUSHBACK ACTIVE' : pushback === 'ready' ? 'PUSHBACK READY' : 'PUSHBACK OFF';
    document.getElementById('status-strip').innerHTML = [
      '<span class="badge ' + (del.blockers ? 'ok' : '') + '">blockers ' + (del.blockers ? 'ON' : 'OFF') + '</span>',
      '<span class="badge ' + (del.external ? 'ok' : '') + '">external ' + (del.external ? 'ON' : 'OFF') + '</span>',
      '<span class="badge ' + (strip.autonomous ? 'ok' : '') + '">autonomous ' + (strip.autonomous ? 'ON' : 'OFF') + '</span>',
      '<span class="badge">AARs ' + mat.aar_count + '/' + mat.min_aars + '</span>',
      '<span class="badge">missions ' + mat.completed_missions + '/' + mat.min_missions + '</span>',
      '<span class="pushback-badge ' + pushbackClass + '">' + pushbackText + '</span>'
    ].join('');

    // Missions
    const missionsEl = document.getElementById('missions');
    missionsEl.innerHTML = '';
    const missions = data.missions || [];
    if (!missions.length) {
      missionsEl.innerHTML = '<div class="empty span-2" style="grid-column:1/-1;"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-6 9l2 2 4-4"/></svg>No active missions</div>';
      return;
    }
    missions.forEach(function (m) {
      const card = document.createElement('div');
      card.className = 'mission-card';
      const buckets = { todo: [], doing: [], done: [] };
      (m.tasks || []).forEach(function (t) { buckets[statusBucket(t.status)].push(t); });
      const total = m.total || (m.done + m.todo + m.doing);
      const pct = total > 0 ? Math.round((m.done / total) * 100) : 0;
      card.innerHTML =
        '<div class="mission-header">' +
          '<h3 class="mission-title">' + m.slug + '</h3>' +
          '<div class="mission-meta">' +
            '<span class="pill ' + (m.active ? 'pill-live' : 'pill-off') + '">' + (m.active ? 'ACTIVE' : 'INACTIVE') + '</span>' +
            '<span class="badge">' + pct + '% (' + m.done + '/' + total + ')</span>' +
          '</div>' +
        '</div>' +
        '<p class="mission-objective">' + (m.objective || '') + '</p>' +
        '<div class="mission-progress"><span style="width:' + pct + '%"></span></div>' +
        '<div class="kanban-mini">';
      ['todo', 'doing', 'done'].forEach(function (col) {
        const c = document.createElement('div');
        c.className = 'kanban-col';
        c.innerHTML = '<h4>' + col.toUpperCase() + '</h4>';
        buckets[col].forEach(function (t) {
          const chip = document.createElement('div');
          chip.className = 'task-chip status-' + col;
          chip.innerHTML = t.id + ' <span class="owner">' + t.owner + '</span>: ' + t.name;
          c.appendChild(chip);
        });
        card.appendChild(c);
      });
      card.innerHTML += '</div>';
      missionsEl.appendChild(card);
    });

    // Cost summary
    const cost = data.cost || {};
    const costEl = document.getElementById('cost-summary');
    costEl.innerHTML = '';
    const costItems = [
      { key: 'total', label: 'Total Cost', value: '$' + (cost.total_usd || 0).toFixed(4), trend: cost.trend },
      { key: 'today', label: 'Today', value: '$' + (cost.today_usd || 0).toFixed(4), trend: null },
      { key: 'week', label: 'This Week', value: '$' + (cost.week_usd || 0).toFixed(4), trend: null },
      { key: 'budget', label: 'Budget', value: '$' + (cost.budget_usd || 0).toFixed(2), trend: null },
    ];
    costItems.forEach(function (item) {
      const div = document.createElement('div');
      div.className = 'cost-item';
      let trendHtml = '';
      if (item.trend) {
        const tClass = item.trend > 0 ? 'up' : item.trend < 0 ? 'down' : '';
        trendHtml = '<div class="cost-trend ' + tClass + '">' + (item.trend > 0 ? '▲' : '▼') + ' ' + Math.abs(item.trend).toFixed(2) + '% vs prev</div>';
      }
      div.innerHTML = '<div class="cost-value">' + item.value + '</div><div class="cost-label">' + item.label + '</div>' + trendHtml;
      costEl.appendChild(div);
    });
    // Budget bar
    const budgetPct = cost.budget_usd > 0 ? Math.min(100, ((cost.total_usd || 0) / cost.budget_usd) * 100) : 0;
    const bar = document.getElementById('budget-bar');
    const barFill = bar.querySelector('span');
    barFill.style.width = budgetPct + '%';
    bar.className = 'budget-bar' + (budgetPct >= 90 ? ' danger' : budgetPct >= 75 ? ' warning' : '');
    const detail = document.getElementById('budget-detail');
    detail.textContent = 'Budget utilization: ' + budgetPct.toFixed(1) + '%' + (cost.budget_usd ? ' of $' + cost.budget_usd.toFixed(2) : ' (no budget set)');

    // Toggles
    const toggles = data.toggles || {};
    const togglesEl = document.getElementById('toggles-grid');
    togglesEl.innerHTML = '';
    const toggleConfigs = [
      { key: 'blockers', label: 'Delegate Blockers', desc: 'Command resolves blockers from brain/ context automatically' },
      { key: 'external', label: 'Delegate External', desc: 'Command approves external publishes and destructive actions' },
      { key: 'autonomous', label: 'Autonomous Mode', desc: 'Command schedules cron jobs and runs idle goal loop' },
    ];
    toggleConfigs.forEach(function (tc) {
      const card = document.createElement('div');
      card.className = 'toggle-card';
      const enabled = toggles[tc.key] === true;
      const pushback = mat.pushback;
      const pushbackActive = pushback === 'active';
      card.innerHTML =
        '<div class="toggle-row">' +
          '<div class="toggle-info">' +
            '<div class="toggle-label">' + tc.label + '</div>' +
            '<div class="toggle-desc">' + tc.desc + '</div>' +
          '</div>' +
          '<label class="toggle-switch">' +
            '<input type="checkbox" data-toggle="' + tc.key + '" ' + (enabled ? 'checked' : '') + (pushbackActive ? ' disabled' : '') + '>' +
            '<span class="toggle-slider"></span>' +
          '</label>' +
        '</div>';
      if (pushbackActive) {
        card.innerHTML += '<div style="margin-top:8px;"><span class="pushback-badge pushback-active">⚠ Pushback active -- ' + mat.min_aars + ' AARs and ' + mat.min_missions + ' missions required</span></div>';
      } else if (pushback === 'ready') {
        card.innerHTML += '<div style="margin-top:8px;"><span class="pushback-badge pushback-ready">✓ Pushback ready -- toggles can be enabled</span></div>';
      } else {
        card.innerHTML += '<div style="margin-top:8px;"><span class="pushback-badge pushback-none">○ Pushback off -- ' + (mat.min_aars - mat.aar_count) + ' more AARs and ' + (mat.min_missions - mat.completed_missions) + ' more missions needed</span></div>';
      }
      togglesEl.appendChild(card);
    });
    // Add toggle listeners
    document.querySelectorAll('[data-toggle]').forEach(function (inp) {
      inp.addEventListener('change', function () {
        toggleSetting(this.dataset.toggle, this.checked);
      });
    });

    // Roster
    const rosterEl = document.getElementById('roster');
    rosterEl.innerHTML = '';
    const operators = data.operators || [];
    if (!operators.length) {
      rosterEl.innerHTML = '<div class="empty"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="10"/><path d="M8 14s1.5 2 4 2 4-2 4-2"/><line x1="9" y1="9" x2="9.01" y2="9"/><line x1="15" y1="9" x2="15.01" y2="9"/></svg>No operators configured</div>';
    } else {
      operators.forEach(function (op) {
        const tasks = (op.tasks || []).map(function (t) { return t.mission + '/' + t.id + ' [' + t.status + ']'; });
        const workload = tasks.length;
        const d = document.createElement('div');
        d.className = 'op-card';
        d.innerHTML =
          '<div class="op-header">' +
            '<div><div class="op-id">' + op.id + '</div><div class="op-title">' + op.title + '</div></div>' +
            '<span class="workload-chip ' + workloadClass(workload) + '">' + workload + ' tasks</span>' +
          '</div>' +
          '<div class="op-workload">' +
            (tasks.length ? tasks.map(function (t) { return '<span class="workload-chip">' + t + '</span>'; }).join('') : '<span class="muted" style="font-size:0.7rem;">(no owned tasks)</span>') +
          '</div>';
        rosterEl.appendChild(d);
      });
    }

    // AARs
    const aarsEl = document.getElementById('aars');
    aarsEl.innerHTML = '';
    const aars = data.aars || [];
    if (!aars.length) {
      aarsEl.innerHTML = '<div class="empty"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M14 2H6a2 2 0 00-2 2v16a2 2 0 002 2h12a2 2 0 002-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><polyline points="10 9 9 9 8 9"/></svg>No AARs recorded yet</div>';
    } else {
      aars.slice().reverse().slice(0, 20).forEach(function (a) {
        const div = document.createElement('div');
        div.className = 'aar-card';
        div.innerHTML =
          '<div class="aar-header">' +
            '<span class="aar-mission">' + (a.mission || 'unknown') + '</span>' +
            '<span class="aar-time">' + (a.timestamp ? new Date(a.timestamp).toLocaleString() : '') + '</span>' +
          '</div>' +
          '<div class="aar-body">' +
            (a.head ? '<div class="aar-field"><span class="aar-field-label">Head</span><div class="aar-field-value">' + a.head + '</div></div>' : '') +
            (a.outcome ? '<div class="aar-field"><span class="aar-field-label">Outcome</span><div class="aar-field-value">' + a.outcome + '</div></div>' : '') +
            (a.friction ? '<div class="aar-field"><span class="aar-field-label">Friction</span><div class="aar-field-value">' + a.friction + '</div></div>' : '') +
            (a.fix ? '<div class="aar-field"><span class="aar-field-label">Fix</span><div class="aar-field-value">' + a.fix + '</div></div>' : '') +
          '</div>';
        aarsEl.appendChild(div);
      });
    }

    // Routing
    const routing = data.routing || {};
    const routingEl = document.getElementById('routing');
    let rhtml = '';
    if (routing.harness) rhtml += '<div class="routing-item"><div class="routing-label">Harness</div><div class="routing-value">' + routing.harness + '</div></div>';
    if (routing.inventory && routing.inventory.length) {
      rhtml += '<div class="routing-item"><div class="routing-label">Model Inventory</div><div class="routing-value">' + routing.inventory.map(function (i) { return i.model_id + ' (' + i.provider + ')'; }).join(', ') + '</div></div>';
    }
    if (routing.learned_overrides && routing.learned_overrides.length) {
      rhtml += '<div class="routing-item"><div class="routing-label">Learned Overrides</div><div class="routing-value">' + routing.learned_overrides.map(function (o) { return o.task_pattern + ' → ' + o.model_id; }).join('; ') + '</div></div>';
    }
    if (routing.bindings && routing.bindings.length) {
      rhtml += '<div class="routing-item"><div class="routing-label">Mission Bindings</div><div class="routing-value">' + routing.bindings.map(function (b) { return b.mission + ' ' + b.bind; }).join('; ') + '</div></div>';
    }
    if (!rhtml) rhtml = '<div class="empty"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12" y2="8.01"/></svg>No routing data</div>';
    routingEl.innerHTML = rhtml;

    // Armory
    const arm = data.armory || {};
    const armoryEl = document.getElementById('armory');
    armoryEl.innerHTML =
      '<div class="armory-item"><span class="armory-label">armory/ecc</span><span class="armory-value">' + (arm.present ? 'present' : 'missing') + '</span></div>' +
      '<div class="armory-item"><span class="armory-label">PINNED_SHA</span><span class="armory-value">' + (arm.pinned_sha || 'unknown') + '</span></div>' +
      '<div class="armory-item"><span class="armory-label">Last Sync</span><span class="armory-value">' + (arm.last_sync || 'never') + '</span></div>';

    // Log tabs
    const tabsEl = document.getElementById('log-tabs');
    const logs = data.operator_logs || [];
    if (!logs.length) {
      tabsEl.innerHTML = '';
      if (!activeLog) {
        document.getElementById('log-view').textContent = 'No operator log files yet. Logs appear when missions write under missions/*/logs/*.log';
      }
    } else {
      tabsEl.innerHTML = '';
      logs.forEach(function (lg) {
        const key = lg.path;
        if (!logBuffers[key]) logBuffers[key] = '';
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'tab' + (activeLog === key ? ' active' : '');
        btn.textContent = lg.mission + '/' + lg.name;
        btn.addEventListener('click', function () {
          activeLog = key;
          document.querySelectorAll('.tab').forEach(function (t) { t.classList.remove('active'); });
          btn.classList.add('active');
          document.getElementById('log-view').textContent = logBuffers[key] || '(waiting for log lines)';
        });
        tabsEl.appendChild(btn);
      });
      if (!activeLog && logs[0]) activeLog = logs[0].path;
    }
  }

  function appendLog(payload) {
    const key = payload.path || '';
    const line = payload.line || '';
    if (!key) return;
    if (!logBuffers[key]) logBuffers[key] = '';
    logBuffers[key] += line + '\n';
    if (key === activeLog) {
      const v = document.getElementById('log-view');
      v.textContent = logBuffers[key];
      v.scrollTop = v.scrollHeight;
    }
  }

  // ===== Toggle API =====
  function toggleSetting(key, enabled) {
    fetch('/api/toggles', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ key: key, enabled: enabled })
    }).then(function (r) {
      if (!r.ok) { alert('Failed to toggle ' + key); location.reload(); }
    }).catch(function () { alert('Network error'); location.reload(); });
  }

  // ===== SSE Connection =====
  function connect() {
    if (sse) { try { sse.close(); } catch (e) {} }
    sse = new EventSource('/events');
    sse.addEventListener('state', function (ev) {
      try { renderState(JSON.parse(ev.data)); pill.textContent = 'live'; pill.className = 'pill pill-live'; } catch (e) {}
    });
    sse.addEventListener('log', function (ev) {
      try { appendLog(JSON.parse(ev.data)); } catch (e) {}
    });
    sse.addEventListener('cost', function (ev) {
      try { renderState({ cost: JSON.parse(ev.data) }); } catch (e) {}
    });
    sse.addEventListener('toggles', function (ev) {
      try { renderState({ toggles: JSON.parse(ev.data) }); } catch (e) {}
    });
    sse.onerror = function () {
      pill.textContent = 'reconnecting';
      pill.className = 'pill pill-recon';
    };
    sse.onopen = function () {
      pill.textContent = 'live';
      pill.className = 'pill pill-live';
    };
  }
  connect();

  // ===== Refresh buttons =====
  document.getElementById('refresh-missions')?.addEventListener('click', function () { location.reload(); });
  document.getElementById('refresh-cost')?.addEventListener('click', function () { fetch('/api/cost').then(r=>r.json()).then(d=>renderState({cost:d})); });
})();
</script>
</body>
</html>
"""


class TOCWebContext:
    def __init__(self, repo_root: Path, poll_interval: float) -> None:
        self.repo_root = repo_root.resolve()
        self.poll_interval = poll_interval
        self.lock = threading.Lock()
        self._log_offsets: dict[str, int] = {}
        self._chat_lock = threading.Lock()
        self._chat_listeners: list[queue.SimpleQueue[bytes]] = []

    def state_snapshot(self) -> dict[str, Any]:
        with self.lock:
            return toc_lib.collect_state(self.repo_root)

    def fingerprint(self) -> str:
        parts: list[str] = []
        for path in toc_lib.watch_paths(self.repo_root):
            safe = toc_lib.safe_under_repo(self.repo_root, path)
            if not safe or not safe.is_file():
                continue
            try:
                data = safe.read_bytes()
                st = safe.stat()
                parts.append("%s:%s:%s:%s" % (safe, st.st_mtime_ns, st.st_size, hashlib.sha256(data).hexdigest()))
            except OSError:
                continue
        return hashlib.sha256("|".join(sorted(parts)).encode()).hexdigest()

    def poll_log_lines(self) -> list[dict[str, str]]:
        events: list[dict[str, str]] = []
        for meta in toc_lib.discover_operator_logs(self.repo_root):
            rel = meta["path"]
            full = self.repo_root / rel
            safe = toc_lib.safe_under_repo(self.repo_root, full)
            if not safe or not safe.is_file():
                continue
            try:
                size = safe.stat().st_size
                offset = self._log_offsets.get(rel, 0)
                if size < offset:
                    offset = 0
                if size == offset:
                    self._log_offsets[rel] = offset
                    continue
                with safe.open("rb") as fh:
                    fh.seek(offset)
                    chunk = fh.read()
                self._log_offsets[rel] = offset + len(chunk)
                text = chunk.decode("utf-8", errors="replace")
                for line in text.splitlines():
                    events.append({"path": rel, "line": line, "mission": meta["mission"], "name": meta["name"]})
            except OSError:
                continue
        return events

    def register_chat_listener(self) -> queue.SimpleQueue[bytes]:
        q: queue.SimpleQueue[bytes] = queue.SimpleQueue()
        with self._chat_lock:
            self._chat_listeners.append(q)
        return q

    def unregister_chat_listener(self, q: queue.SimpleQueue[bytes]) -> None:
        with self._chat_lock:
            try:
                self._chat_listeners.remove(q)
            except ValueError:
                pass

    def broadcast_chat(self, entry: dict[str, Any]) -> None:
        data = json.dumps(entry, separators=(",", ":"))
        frame = ("event: chat\ndata: %s\n\n" % data).encode("utf-8")
        with self._chat_lock:
            for listener in self._chat_listeners:
                listener.put(frame)


def pid_alive(pid: int) -> bool:
    if pid <= 0:
        return False
    try:
        os.kill(pid, 0)
    except OSError:
        return False
    return True


def read_meta(repo: Path) -> dict[str, Any] | None:
    meta_path = repo / ".toc-web.json"
    if not meta_path.is_file():
        return None
    try:
        return json.loads(meta_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None


def write_meta(repo: Path, meta: dict[str, Any]) -> None:
    path = repo / ".toc-web.json"
    path.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")


def remove_meta(repo: Path) -> None:
    path = repo / ".toc-web.json"
    try:
        path.unlink()
    except FileNotFoundError:
        pass


def should_open_browser(no_open: bool) -> bool:
    if no_open:
        return False
    if os.environ.get("SSH_CONNECTION") or os.environ.get("SSH_TTY"):
        return False
    if sys.platform.startswith("linux"):
        if not os.environ.get("DISPLAY") and not os.environ.get("WAYLAND_DISPLAY"):
            return False
    return True


def open_browser(url: str) -> None:
    try:
        if webbrowser.open(url):
            return
    except Exception:
        pass
    for cmd in (
        ["xdg-open", url],
        ["open", url],
        ["termux-open-url", url],
    ):
        try:
            if subprocess.run(
                ["which", cmd[0]],
                capture_output=True,
                check=False,
            ).returncode == 0:
                subprocess.run(cmd, check=False, capture_output=True)
                return
        except Exception:
            continue


def make_handler(ctx: TOCWebContext):
    class Handler(BaseHTTPRequestHandler):
        server_version = "TFN-TOC/1.0"

        def log_message(self, fmt: str, *args: Any) -> None:
            return

        def do_GET(self) -> None:
            parsed = urlparse(self.path)
            path = parsed.path
            if path not in ALLOWED_GET:
                self.send_error(404)
                return
            if path == "/":
                body = DASHBOARD_HTML.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return
            if path == "/api/state":
                payload = json.dumps(ctx.state_snapshot(), separators=(",", ":")).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Cache-Control", "no-store")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)
                return
            if path == "/api/telemetry":
                qs = parse_qs(parsed.query)
                mission = (qs.get("mission") or [""])[0]
                err, status, payload = toc_actions.compute_operator_telemetry(
                    ctx.repo_root, mission, ctx.state_snapshot()
                )
                if err:
                    self._json_error(status, err)
                    return
                body = toc_actions.telemetry_json(payload or {})
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Cache-Control", "no-store")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return
            if path == "/api/chat":
                qs = parse_qs(parsed.query)
                mission = (qs.get("mission") or [""])[0]
                limit_raw = (qs.get("limit") or [None])[0]
                err, status = toc_chat.validate_mission_slug(ctx.repo_root, mission)
                if err:
                    self._json_error(status, err)
                    return
                limit = toc_chat.normalize_limit(limit_raw)
                messages = toc_chat.read_messages(ctx.repo_root, mission, limit)
                body = {"mission": mission, "messages": messages}
                payload = json.dumps(body, separators=(",", ":")).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Cache-Control", "no-store")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)
                return
            if path == "/api/cost":
                state = ctx.state_snapshot()
                cost = state.get("cost", {})
                payload = json.dumps(cost, separators=(",", ":")).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Cache-Control", "no-store")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)
                return
            if path == "/api/toggles":
                state = ctx.state_snapshot()
                toggles = {
                    "blockers": state.get("status_strip", {}).get("delegation", {}).get("blockers", False),
                    "external": state.get("status_strip", {}).get("delegation", {}).get("external", False),
                    "autonomous": state.get("status_strip", {}).get("autonomous", False),
                }
                payload = json.dumps(toggles, separators=(",", ":")).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Cache-Control", "no-store")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)
                return
            if path == "/events":
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.send_header("Cache-Control", "no-store")
                self.send_header("Connection", "keep-alive")
                self.end_headers()
                self._sse_stream()
                return

        def do_POST(self) -> None:
            parsed = urlparse(self.path)
            if parsed.path not in ("/api/chat", BOARD_MOVE_PATH, TOGGLE_PATH):
                self.send_error(404)
                return
            length = int(self.headers.get("Content-Length", "0") or "0")
            if length <= 0:
                self._json_error(400, "empty body")
                return
            max_len = toc_chat.MAX_TEXT_BYTES + 4096
            if parsed.path == BOARD_MOVE_PATH:
                max_len = toc_actions.MAX_BOARD_POST_BYTES
            if length > max_len:
                self._json_error(413, "payload too large")
                return
            try:
                raw = self.rfile.read(length)
                body = json.loads(raw.decode("utf-8"))
            except (json.JSONDecodeError, UnicodeDecodeError):
                self._json_error(400, "invalid json")
                return
            if not isinstance(body, dict):
                self._json_error(400, "body must be a json object")
                return
            if parsed.path == TOGGLE_PATH:
                key = body.get("key", "")
                enabled = bool(body.get("enabled", False))
                if key not in ("blockers", "external", "autonomous"):
                    self._json_error(400, "invalid toggle key")
                    return
                config = toc_config.load_config(ctx.repo_root)
                config_map = {"blockers": "DELEGATE_BLOCKERS", "external": "DELEGATE_EXTERNAL", "autonomous": "AUTONOMOUS_MODE"}
                config[config_map[key]] = "true" if enabled else "false"
                toc_config.write_config(ctx.repo_root, config)
                # Broadcast toggle change via SSE
                toggles = {
                    "blockers": config["DELEGATE_BLOCKERS"] == "true",
                    "external": config["DELEGATE_EXTERNAL"] == "true",
                    "autonomous": config["AUTONOMOUS_MODE"] == "true",
                }
                frame = ("event: toggles\ndata: %s\n\n" % json.dumps(toggles, separators=(",", ":"))).encode("utf-8")
                with ctx._chat_lock:
                    for listener in ctx._chat_listeners:
                        try:
                            listener.put(frame)
                        except Exception:
                            pass
                payload = json.dumps({"key": key, "enabled": enabled}, separators=(",", ":")).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Cache-Control", "no-store")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)
                return
            if parsed.path == BOARD_MOVE_PATH:
                err, status, mission, task_id, move_status = toc_actions.validate_board_move_body(
                    body
                )
                if err:
                    self._json_error(status, err)
                    return
                slug_err, slug_status = toc_chat.validate_mission_slug(ctx.repo_root, mission)
                if slug_err:
                    self._json_error(slug_status, slug_err)
                    return
                move_err, move_code, task = toc_actions.move_board_task(
                    ctx.repo_root, mission, task_id, move_status
                )
                if move_err:
                    self._json_error(move_code, move_err)
                    return
                payload = json.dumps(
                    {"mission": mission, "task": task}, separators=(",", ":")
                ).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Cache-Control", "no-store")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)
                return
            err, status, mission, text = toc_chat.validate_post_body(body)
            if err:
                self._json_error(status, err)
                return
            slug_err, slug_status = toc_chat.validate_mission_slug(ctx.repo_root, mission)
            if slug_err:
                self._json_error(slug_status, slug_err)
                return
            sender = body.get("sender", "user")
            if not isinstance(sender, str) or sender not in toc_chat.ALLOWED_SENDERS:
                sender = "user"
            entry = toc_chat.append_message(ctx.repo_root, mission, sender, text)
            ctx.broadcast_chat(entry)
            payload = json.dumps(entry, separators=(",", ":")).encode("utf-8")
            self.send_response(201)
            self.send_header("Content-Type", "application/json")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

        def _json_error(self, code: int, message: str) -> None:
            payload = json.dumps({"error": message}, separators=(",", ":")).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

        def _sse_write(self, chunk: bytes) -> bool:
            try:
                self.wfile.write(chunk)
                self.wfile.flush()
                return True
            except (BrokenPipeError, ConnectionResetError, OSError):
                return False

        def _sse_stream(self) -> None:
            chat_q = ctx.register_chat_listener()
            try:
                state = ctx.state_snapshot()
                data = json.dumps(state, separators=(",", ":"))
                if not self._sse_write(("event: state\ndata: %s\n\n" % data).encode("utf-8")):
                    return
                last_fp = ctx.fingerprint()
                last_heartbeat = time.monotonic()
                last_cost_emit = time.monotonic()
                last_toggles_emit = time.monotonic()
                while True:
                    while True:
                        try:
                            frame = chat_q.get_nowait()
                        except queue.Empty:
                            break
                        if not self._sse_write(frame):
                            return
                    time.sleep(ctx.poll_interval)
                    while True:
                        try:
                            frame = chat_q.get_nowait()
                        except queue.Empty:
                            break
                        if not self._sse_write(frame):
                            return
                    fp = ctx.fingerprint()
                    if fp != last_fp:
                        last_fp = fp
                        state = ctx.state_snapshot()
                        data = json.dumps(state, separators=(",", ":"))
                        if not self._sse_write(
                            ("event: state\ndata: %s\n\n" % data).encode("utf-8")
                        ):
                            return
                    for ev in ctx.poll_log_lines():
                        line = json.dumps(ev, separators=(",", ":"))
                        if not self._sse_write(
                            ("event: log\ndata: %s\n\n" % line).encode("utf-8")
                        ):
                            return
                    now = time.monotonic()
                    if now - last_heartbeat >= 15.0:
                        last_heartbeat = now
                        if not self._sse_write(b": heartbeat\n\n"):
                            return
                    # Emit cost updates every 30 seconds
                    if now - last_cost_emit >= 30.0:
                        last_cost_emit = now
                        state = ctx.state_snapshot()
                        cost = state.get("cost", {})
                        if cost:
                            frame = ("event: cost\ndata: %s\n\n" % json.dumps(cost, separators=(",", ":"))).encode("utf-8")
                            if not self._sse_write(frame):
                                return
                    # Emit toggles updates every 30 seconds
                    if now - last_toggles_emit >= 30.0:
                        last_toggles_emit = now
                        state = ctx.state_snapshot()
                        toggles = state.get("toggles", {})
                        if toggles:
                            frame = ("event: toggles\ndata: %s\n\n" % json.dumps(toggles, separators=(",", ":"))).encode("utf-8")
                            if not self._sse_write(frame):
                                return
            except Exception:
                return
            finally:
                ctx.unregister_chat_listener(chat_q)

    return Handler


class ReuseHTTPServer(ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Task Force Null web TOC")
    parser.add_argument("--repo-root", default=str(SCRIPT_DIR.parent))
    parser.add_argument("--port", type=int, default=None)
    parser.add_argument("--no-open", action="store_true")
    parser.add_argument("--poll-interval", type=float, default=1.0)
    return parser.parse_args()


def resolve_port(args: argparse.Namespace) -> int:
    env = os.environ.get("TFN_TOC_PORT", "").strip()
    if args.port is not None:
        return int(args.port)
    if env:
        return int(env)
    return 0


def main() -> int:
    args = parse_args()
    repo = Path(args.repo_root).resolve()
    if not repo.is_dir():
        print("toc-web: invalid repo root: %s" % repo, file=sys.stderr)
        return 2

    existing = read_meta(repo)
    if existing:
        ex_root = str(existing.get("repo_root", ""))
        ex_pid = int(existing.get("pid", 0) or 0)
        ex_url = existing.get("url", "")
        if ex_root == str(repo) and pid_alive(ex_pid) and ex_url:
            print(ex_url, flush=True)
            return 0

    port_want = resolve_port(args)
    ctx = TOCWebContext(repo, max(0.2, float(args.poll_interval)))
    handler = make_handler(ctx)
    httpd = ReuseHTTPServer(("127.0.0.1", port_want), handler)
    host, port = httpd.server_address
    url = "http://127.0.0.1:%s" % port
    started = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    meta = {
        "pid": os.getpid(),
        "port": port,
        "url": url,
        "started_at": started,
        "repo_root": str(repo),
    }
    write_meta(repo, meta)

    shutting_down = threading.Event()

    def shutdown(signum: int, _frame: Any) -> None:
        if shutting_down.is_set():
            return
        shutting_down.set()
        remove_meta(repo)
        threading.Thread(target=httpd.shutdown, daemon=True).start()

    signal.signal(signal.SIGINT, shutdown)
    signal.signal(signal.SIGTERM, shutdown)

    print(url, flush=True)
    if should_open_browser(args.no_open):
        threading.Thread(target=lambda: open_browser(url), daemon=True).start()

    try:
        httpd.serve_forever()
    finally:
        remove_meta(repo)
        httpd.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())