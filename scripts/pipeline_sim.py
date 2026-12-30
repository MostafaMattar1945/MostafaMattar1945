#!/usr/bin/env python3
"""Interactive Medallion Data Pipeline Sandbox for GitHub Profile README."""

from __future__ import annotations

import datetime
import html
import json
import os
import random
import re
import urllib.parse
from pathlib import Path

REPO = "MostafaMattar1945/MostafaMattar1945"
ROOT = Path(__file__).resolve().parent.parent
STATE_PATH = ROOT / "data" / "pipeline_state.json"
SVG_PATH = ROOT / "assets" / "pipeline_live.svg"
README_PATH = ROOT / "README.md"

TICKERS = [
    ("BTCUSDT", 89500.0, 98500.0),
    ("ETHUSDT", 3100.0, 3850.0),
    ("SOLUSDT", 175.0, 240.0),
    ("BNBUSDT", 610.0, 720.0),
]

BAD_PAYLOADS = [
    "price: -42.00",
    "price: null",
    "price: 0.00",
    "symbol: NULL, price: -9.99",
]


def now_utc() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def load_state() -> dict:
    return json.loads(STATE_PATH.read_text(encoding="utf-8"))


def save_state(state: dict) -> None:
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")


def record_event(state: dict, user: str, action: str, summary: str, status: str) -> None:
    entry = {
        "user": user,
        "action": action,
        "summary": summary,
        "status": status,
        "timestamp": now_utc(),
    }
    state["last_event"] = entry
    log = state.setdefault("audit_log", [])
    log.insert(0, entry)
    state["audit_log"] = log[:8]
    contribs = state.setdefault("contributors", {})
    contribs[user] = contribs.get(user, 0) + 1


def process_command(state: dict, title: str, user: str) -> str:
    parts = [p.strip().lower() for p in title.split("|")]
    action = parts[1] if len(parts) > 1 else ""

    if action == "tick":
        sym, lo, hi = random.choice(TICKERS)
        price = round(random.uniform(lo, hi), 2)
        state["total_ingested"] += 1
        state["bronze_queue"] += 1
        summary = f"Ingested {sym} @ ${price:,.2f} -> Bronze queue"
        record_event(state, user, "tick", summary, "QUEUED")
        return f"⚡ **@{user}** ingested `{sym} @ ${price:,.2f}` into **Kafka → Bronze**! ({state['bronze_queue']} queued for next Airflow DAG run)"

    if action == "bad":
        bad = random.choice(BAD_PAYLOADS)
        state["total_ingested"] += 1
        state["nifi_dropped"] += 1
        summary = f"NiFi quarantined bad event ({bad})"
        record_event(state, user, "bad", summary, "DROPPED")
        rate = (state["nifi_dropped"] / max(1, state["total_ingested"])) * 100
        return f"🛡️ **Apache NiFi** caught and quarantined **@{user}**'s malformed record (`{bad}`) before Spark! Total drop rate: **{rate:.1f}%**."

    if action == "run_dag":
        queued = state["bronze_queue"]
        state["dag_runs"] += 1
        if queued > 0:
            state["bronze_queue"] = 0
            state["silver_cleaned"] += queued
            state["gold_served"] += queued
            summary = f"Airflow DAG #{state['dag_runs']} promoted {queued} row(s) -> Gold OHLCV"
            record_event(state, user, "run_dag", summary, "OK")
            return f"⚙️ **@{user}** triggered **Airflow DAG #{state['dag_runs']}** — PySpark promoted **{queued} Bronze event(s)** into **Silver → Gold**!"
        else:
            summary = f"Airflow DAG #{state['dag_runs']} verified Gold tables (0 queued)"
            record_event(state, user, "run_dag", summary, "OK")
            return f"⚙️ **@{user}** triggered **Airflow DAG #{state['dag_runs']}** — Gold OHLCV tables verified & up to date!"

    if action == "ping":
        summary = f"@{user} signed the live pipeline audit log"
        record_event(state, user, "ping", summary, "SIGNED")
        return f"✨ Welcome **@{user}**! Your handle is now recorded in the live pipeline audit log."

    return "Unknown pipeline command. Use one of the interactive buttons on the profile README!"


def render_svg(state: dict) -> str:
    ingested = state["total_ingested"]
    dropped = state["nifi_dropped"]
    queued = state["bronze_queue"]
    silver = state["silver_cleaned"]
    gold = state["gold_served"]
    dags = state["dag_runs"]
    drop_pct = (dropped / max(1, ingested)) * 100
    pass_pct = 100.0 - drop_pct

    last = state.get("last_event") or {}
    last_user = html.escape(str(last.get("user", "MostafaMattar1945")))
    last_summary = html.escape(str(last.get("summary", "Pipeline initialized")))
    last_status = html.escape(str(last.get("status", "OK")))
    status_color = "#FF6B6B" if last_status == "DROPPED" else ("#F0C46C" if last_status == "QUEUED" else "#56CCFF")
    bronze_stroke = "#F0C46C" if queued > 0 else "#CD7F32"

    return f'''<svg width="960" height="340" viewBox="0 0 960 340" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Interactive Live Data Pipeline Dashboard">
  <defs>
    <linearGradient id="pbg" x1="0" y1="0" x2="960" y2="340" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#01041B" />
      <stop offset="100%" stop-color="#0B1B30" />
    </linearGradient>
    <linearGradient id="track" x1="105" y1="0" x2="855" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#2596FF" />
      <stop offset="55%" stop-color="#56CCFF" />
      <stop offset="100%" stop-color="#F0C46C" />
    </linearGradient>
    <linearGradient id="bronzeFill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#3A2511" />
      <stop offset="100%" stop-color="#1A1109" />
    </linearGradient>
    <linearGradient id="goldFill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#3B2D12" />
      <stop offset="100%" stop-color="#1B1508" />
    </linearGradient>
    <filter id="gBlue" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="4" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <filter id="gGold" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="4" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <pattern id="pgrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="#163A66" stroke-width="0.6" stroke-opacity="0.3" />
    </pattern>
    <style>
      .stream {{ stroke-dasharray: 8 6; animation: moveDash 1.2s linear infinite; }}
      .pulse {{ animation: pAnim 1.8s ease-in-out infinite; }}
      .spin-slow {{ transform-origin: 668px 108px; animation: spinAnim 14s linear infinite; }}
      @keyframes moveDash {{ to {{ stroke-dashoffset: -28; }} }}
      @keyframes pAnim {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @keyframes spinAnim {{ to {{ transform: rotate(360deg); }} }}
    </style>
  </defs>

  <!-- Container -->
  <rect x="1" y="1" width="958" height="338" rx="16" fill="url(#pbg)" stroke="#163A66" stroke-width="2" />
  <rect x="2" y="2" width="956" height="336" rx="15" fill="url(#pgrid)" />

  <!-- Top Bar -->
  <circle cx="30" cy="28" r="5" fill="#56CCFF" class="pulse" filter="url(#gBlue)" />
  <text x="44" y="32" fill="#FFFFFF" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="13" font-weight="700" letter-spacing="0.8">LIVE MEDALLION PIPELINE SANDBOX</text>
  <rect x="742" y="15" width="196" height="26" rx="6" fill="#071226" stroke="#163A66" stroke-width="1.2" />
  <text x="840" y="32" text-anchor="middle" fill="#56CCFF" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11" font-weight="600">AIRFLOW DAG RUNS: {dags}</text>

  <!-- Animated Main Flow Track connecting all 5 symbols -->
  <line x1="105" y1="108" x2="855" y2="108" stroke="url(#track)" stroke-width="3" class="stream" />
  <!-- Quarantine Drop Track from NiFi Funnel Nozzle -->
  <path d="M 292 146 L 292 238 L 348 238" stroke="#FF6B6B" stroke-width="2" stroke-dasharray="5 4" class="stream" />

  <!-- Flowing Glowing Data Packets -->
  <circle r="4.5" fill="#56CCFF" filter="url(#gBlue)">
    <animateMotion dur="3.4s" repeatCount="indefinite" path="M 105,108 L 855,108" />
  </circle>
  <circle r="4" fill="#F0C46C" filter="url(#gGold)">
    <animateMotion dur="3.4s" begin="1.7s" repeatCount="indefinite" path="M 105,108 L 855,108" />
  </circle>
  <circle r="3.5" fill="#FF6B6B">
    <animateMotion dur="2.5s" repeatCount="indefinite" path="M 292,146 L 292,238 L 348,238" />
  </circle>

  <!-- 01 · KAFKA SYMBOL (Node Cluster Circle) -->
  <circle cx="105" cy="108" r="38" fill="#071226" stroke="#2596FF" stroke-width="2" />
  <line x1="105" y1="108" x2="105" y2="85" stroke="#56CCFF" stroke-width="2.2" />
  <line x1="105" y1="108" x2="124" y2="119" stroke="#56CCFF" stroke-width="2.2" />
  <line x1="105" y1="108" x2="86" y2="119" stroke="#56CCFF" stroke-width="2.2" />
  <circle cx="105" cy="108" r="7.5" fill="#2596FF" stroke="#FFFFFF" stroke-width="1.8" />
  <circle cx="105" cy="84" r="5" fill="#071226" stroke="#56CCFF" stroke-width="2" />
  <circle cx="125" cy="120" r="5" fill="#071226" stroke="#56CCFF" stroke-width="2" />
  <circle cx="85" cy="120" r="5" fill="#071226" stroke="#56CCFF" stroke-width="2" />
  <text x="105" y="168" text-anchor="middle" fill="#56CCFF" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700">KAFKA INGEST</text>
  <text x="105" y="196" text-anchor="middle" fill="#FFFFFF" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="24" font-weight="800">{ingested}</text>
  <text x="105" y="213" text-anchor="middle" fill="#7D98B6" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10">events pushed</text>

  <!-- 02 · NIFI FILTER SYMBOL (Quality Gate Funnel) -->
  <circle cx="292" cy="108" r="38" fill="#071226" stroke="#2596FF" stroke-width="2" />
  <path d="M 270 89 H 314 L 298 111 V 131 L 286 125 V 111 Z" fill="#0B1B30" stroke="#56CCFF" stroke-width="2.2" stroke-linejoin="round" />
  <line x1="278" y1="96" x2="306" y2="96" stroke="#2596FF" stroke-width="1.6" />
  <text x="292" y="168" text-anchor="middle" fill="#56CCFF" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700">NIFI FILTER</text>
  <text x="292" y="196" text-anchor="middle" fill="#56CCFF" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="22" font-weight="800">{pass_pct:.1f}%</text>
  <text x="292" y="213" text-anchor="middle" fill="#7D98B6" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10">pass rate</text>

  <!-- 03 · BRONZE QUEUE SYMBOL (Data Lake Cylinder) -->
  <ellipse cx="480" cy="84" rx="28" ry="10" fill="#2A1B0E" stroke="{bronze_stroke}" stroke-width="2" />
  <path d="M 452 84 V 132 A 28 10 0 0 0 508 132 V 84" fill="url(#bronzeFill)" stroke="{bronze_stroke}" stroke-width="2" />
  <path d="M 452 100 A 28 10 0 0 0 508 100" fill="none" stroke="{bronze_stroke}" stroke-width="1.5" stroke-opacity="0.7" />
  <path d="M 452 116 A 28 10 0 0 0 508 116" fill="none" stroke="{bronze_stroke}" stroke-width="1.5" stroke-opacity="0.7" />
  <ellipse cx="480" cy="84" rx="28" ry="10" fill="#3B2512" stroke="{bronze_stroke}" stroke-width="2" />
  <text x="480" y="168" text-anchor="middle" fill="#CD7F32" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700">BRONZE LAKE</text>
  <text x="480" y="196" text-anchor="middle" fill="#FFFFFF" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="24" font-weight="800">{queued}</text>
  <text x="480" y="213" text-anchor="middle" fill="#7D98B6" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10">in DAG queue</text>

  <!-- 04 · SILVER SPARK SYMBOL (Glowing 8-Point Starburst) -->
  <circle cx="668" cy="108" r="38" fill="#071226" stroke="#56CCFF" stroke-width="2" />
  <g class="spin-slow">
    <path d="M 668 80 L 674 98 L 692 94 L 678 108 L 692 122 L 674 118 L 668 136 L 662 118 L 644 122 L 658 108 L 644 94 L 662 98 Z" fill="#102B4D" stroke="#56CCFF" stroke-width="2" stroke-linejoin="round" />
  </g>
  <circle cx="668" cy="108" r="6" fill="#E6F4FF" filter="url(#gBlue)" />
  <text x="668" y="168" text-anchor="middle" fill="#C0C8D4" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700">SILVER SPARK</text>
  <text x="668" y="196" text-anchor="middle" fill="#FFFFFF" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="24" font-weight="800">{silver}</text>
  <text x="668" y="213" text-anchor="middle" fill="#7D98B6" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10">cleaned rows</text>

  <!-- 05 · GOLD OHLCV SYMBOL (Golden Hexagon + Candlestick Bars) -->
  <polygon points="855,68 891,88 891,128 855,148 819,128 819,88" fill="url(#goldFill)" stroke="#F0C46C" stroke-width="2.2" />
  <!-- Candlestick bars inside Gold Hexagon -->
  <line x1="839" y1="95" x2="839" y2="124" stroke="#C9A35A" stroke-width="1.8" />
  <rect x="835" y="103" width="8" height="14" rx="1.5" fill="#C9A35A" />
  <line x1="855" y1="88" x2="855" y2="122" stroke="#F0C46C" stroke-width="1.8" />
  <rect x="851" y="95" width="8" height="18" rx="1.5" fill="#F0C46C" />
  <line x1="871" y1="84" x2="871" y2="118" stroke="#FFE394" stroke-width="1.8" />
  <rect x="867" y="90" width="8" height="16" rx="1.5" fill="#FFE394" />
  <text x="855" y="168" text-anchor="middle" fill="#F0C46C" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700">GOLD OHLCV</text>
  <text x="855" y="196" text-anchor="middle" fill="#F0C46C" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="24" font-weight="800">{gold}</text>
  <text x="855" y="213" text-anchor="middle" fill="#C9A35A" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10">served rows</text>

  <!-- NiFi Quarantine Shield Pill -->
  <rect x="350" y="223" width="318" height="30" rx="8" fill="#271012" stroke="#7A1116" stroke-width="1.4" />
  <path d="M 368 231 L 376 234 V 240 C 376 244 372.5 247 368 248.5 C 363.5 247 360 244 360 240 V 234 Z" fill="none" stroke="#FF6B6B" stroke-width="1.6" />
  <text x="386" y="242" fill="#FF6B6B" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11.5" font-weight="700">QUARANTINED: {dropped} bad row(s) ({drop_pct:.1f}%)</text>

  <!-- Live Event Log Strip -->
  <rect x="28" y="274" width="904" height="44" rx="9" fill="#050D1E" stroke="#163A66" stroke-width="1.4" />
  <rect x="40" y="286" width="76" height="20" rx="5" fill="#0B1B30" stroke="{status_color}" stroke-width="1.2" />
  <text x="78" y="300" text-anchor="middle" fill="{status_color}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700">{last_status}</text>
  <text x="128" y="301" fill="#E6F4FF" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12.5">@{last_user}: {last_summary}</text>
</svg>
'''


def issue_link(cmd: str, label: str) -> str:
    body = "Just click 'Submit new issue' without editing the title. The GitHub Action will execute the pipeline step and update the live dashboard in ~15 seconds!"
    q = urllib.parse.urlencode({"title": f"pipeline|{cmd}", "body": body})
    return f"[{label}](https://github.com/{REPO}/issues/new?{q})"


def render_readme_block(state: dict) -> str:
    ver = f"{state['total_ingested']}-{state['dag_runs']}-{len(state.get('audit_log', []))}"

    buttons = " &nbsp;|&nbsp; ".join(
        [
            issue_link("tick", "**⚡ Ingest Live Tick**"),
            issue_link("bad", "**🧪 Inject Bad Record**"),
            issue_link("run_dag", "**⚙️ Run Airflow DAG**"),
            issue_link("ping", "**✨ Sign Pipeline Log**"),
        ]
    )

    log_lines = []
    for item in state.get("audit_log", [])[:6]:
        icon = "🛡️" if item["status"] == "DROPPED" else ("⚡" if item["status"] == "QUEUED" else ("✨" if item["status"] == "SIGNED" else "⚙️"))
        log_lines.append(
            f"- {icon} `[{item['status']}]` **@{item['user']}** — {item['summary']} *({item['timestamp']})*"
        )
    log_md = "\n".join(log_lines) if log_lines else "- *No events yet — trigger the first run!*"

    contribs = state.get("contributors", {})
    top = sorted(contribs.items(), key=lambda kv: (-kv[1], kv[0]))[:6]
    contrib_md = " · ".join(f"**@{u}** ({n})" for u, n in top) if top else "*Trigger an event to appear here!*"

    return "\n".join(
        [
            "<!-- PIPELINE:START -->",
            '<div align="center">',
            "",
            f'<img src="./assets/pipeline_live.svg?v={ver}" alt="Interactive Live Medallion Data Pipeline" width="100%" />',
            "",
            buttons,
            "",
            "</div>",
            "",
            "<details>",
            "<summary><strong>Live Pipeline Audit Log & Top Triggers</strong></summary>",
            "",
            log_md,
            "",
            f"**Top Pipeline Contributors:** {contrib_md}",
            "</details>",
            "<!-- PIPELINE:END -->",
        ]
    )


def update_readme(state: dict) -> None:
    if not README_PATH.exists():
        return
    content = README_PATH.read_text(encoding="utf-8")
    block = render_readme_block(state)
    pattern = re.compile(r"<!-- PIPELINE:START -->.*?<!-- PIPELINE:END -->", re.DOTALL)
    if pattern.search(content):
        content = pattern.sub(block, content)
        README_PATH.write_text(content, encoding="utf-8")


def main() -> None:
    state = load_state()
    title = os.environ.get("ISSUE_TITLE", "").strip()
    user = os.environ.get("ISSUE_USER", "visitor").strip() or "visitor"

    msg = "Rendered live pipeline dashboard."
    if title.lower().startswith("pipeline|"):
        msg = process_command(state, title, user)

    save_state(state)
    SVG_PATH.parent.mkdir(parents=True, exist_ok=True)
    SVG_PATH.write_text(render_svg(state), encoding="utf-8")
    update_readme(state)
    print(msg)


if __name__ == "__main__":
    main()
