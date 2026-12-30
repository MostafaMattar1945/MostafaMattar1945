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
    queue_stroke = "#F0C46C" if queued > 0 else "#1E4B80"

    return f'''<svg width="960" height="310" viewBox="0 0 960 310" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Interactive Live Data Pipeline Dashboard">
  <defs>
    <linearGradient id="pbg" x1="0" y1="0" x2="960" y2="310" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#01041B" />
      <stop offset="100%" stop-color="#0B1B30" />
    </linearGradient>
    <linearGradient id="track" x1="60" y1="0" x2="900" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#2596FF" />
      <stop offset="55%" stop-color="#56CCFF" />
      <stop offset="100%" stop-color="#C9A35A" />
    </linearGradient>
    <filter id="gBlue" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="3.5" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <pattern id="pgrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="#163A66" stroke-width="0.6" stroke-opacity="0.3" />
    </pattern>
    <style>
      .stream {{ stroke-dasharray: 8 6; animation: moveDash 1.2s linear infinite; }}
      .pulse {{ animation: pAnim 1.8s ease-in-out infinite; }}
      @keyframes moveDash {{ to {{ stroke-dashoffset: -28; }} }}
      @keyframes pAnim {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    </style>
  </defs>

  <!-- Container -->
  <rect x="1" y="1" width="958" height="308" rx="16" fill="url(#pbg)" stroke="#163A66" stroke-width="2" />
  <rect x="2" y="2" width="956" height="306" rx="15" fill="url(#pgrid)" />

  <!-- Top Bar -->
  <circle cx="30" cy="28" r="5" fill="#56CCFF" class="pulse" filter="url(#gBlue)" />
  <text x="44" y="32" fill="#FFFFFF" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="13" font-weight="700" letter-spacing="0.8">LIVE MEDALLION PIPELINE SANDBOX</text>
  <rect x="742" y="15" width="196" height="26" rx="6" fill="#071226" stroke="#163A66" stroke-width="1.2" />
  <text x="840" y="32" text-anchor="middle" fill="#56CCFF" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11" font-weight="600">AIRFLOW DAG RUNS: {dags}</text>

  <!-- Animated Main Flow Track -->
  <line x1="115" y1="128" x2="845" y2="128" stroke="url(#track)" stroke-width="3" class="stream" />
  <!-- Quarantine Branch from NiFi down -->
  <path d="M 300 172 L 300 206 L 340 206" stroke="#FF6B6B" stroke-width="2" stroke-dasharray="5 4" class="stream" />

  <!-- Flowing Data Packets -->
  <circle r="4.5" fill="#56CCFF" filter="url(#gBlue)">
    <animateMotion dur="3.2s" repeatCount="indefinite" path="M 115,128 L 845,128" />
  </circle>
  <circle r="4" fill="#F0C46C">
    <animateMotion dur="3.2s" begin="1.6s" repeatCount="indefinite" path="M 115,128 L 845,128" />
  </circle>
  <circle r="3.5" fill="#FF6B6B">
    <animateMotion dur="2.6s" repeatCount="indefinite" path="M 300,172 L 300,206 L 340,206" />
  </circle>

  <!-- Stage 1: KAFKA INGEST -->
  <rect x="28" y="74" width="166" height="100" rx="11" fill="#071226" stroke="#2596FF" stroke-width="1.8" />
  <text x="44" y="96" fill="#56CCFF" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700">01 · KAFKA INGEST</text>
  <text x="44" y="136" fill="#FFFFFF" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="30" font-weight="800">{ingested}</text>
  <text x="44" y="158" fill="#8BA4C0" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5">total events pushed</text>

  <!-- Stage 2: NIFI QUALITY GATE -->
  <rect x="217" y="74" width="166" height="100" rx="11" fill="#071226" stroke="#2596FF" stroke-width="1.8" />
  <text x="233" y="96" fill="#56CCFF" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700">02 · NIFI FILTER</text>
  <text x="233" y="136" fill="#56CCFF" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="28" font-weight="800">{pass_pct:.1f}%</text>
  <text x="233" y="158" fill="#8BA4C0" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5">quality pass rate</text>

  <!-- Stage 3: BRONZE QUEUE -->
  <rect x="406" y="74" width="166" height="100" rx="11" fill="#071226" stroke="{queue_stroke}" stroke-width="1.8" />
  <text x="422" y="96" fill="#CD7F32" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700">03 · BRONZE QUEUE</text>
  <text x="422" y="136" fill="#FFFFFF" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="30" font-weight="800">{queued}</text>
  <text x="422" y="158" fill="#8BA4C0" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5">awaiting Airflow DAG</text>

  <!-- Stage 4: SILVER SPARK -->
  <rect x="595" y="74" width="166" height="100" rx="11" fill="#071226" stroke="#56CCFF" stroke-width="1.8" />
  <text x="611" y="96" fill="#C0C8D4" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700">04 · SILVER SPARK</text>
  <text x="611" y="136" fill="#FFFFFF" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="30" font-weight="800">{silver}</text>
  <text x="611" y="158" fill="#8BA4C0" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5">cleaned &amp; typed rows</text>

  <!-- Stage 5: GOLD SERVE -->
  <rect x="784" y="74" width="150" height="100" rx="11" fill="#241C0E" stroke="#C9A35A" stroke-width="1.8" />
  <text x="798" y="96" fill="#F0C46C" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700">05 · GOLD OHLCV</text>
  <text x="798" y="136" fill="#F0C46C" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="30" font-weight="800">{gold}</text>
  <text x="798" y="158" fill="#C9A35A" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5">analytics-ready</text>

  <!-- NiFi Quarantine Pill -->
  <rect x="342" y="191" width="290" height="30" rx="7" fill="#271012" stroke="#7A1116" stroke-width="1.4" />
  <text x="356" y="210" fill="#FF6B6B" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11.5" font-weight="700">QUARANTINED: {dropped} bad row(s) ({drop_pct:.1f}%)</text>

  <!-- Live Event Log Strip -->
  <rect x="28" y="242" width="906" height="44" rx="9" fill="#050D1E" stroke="#163A66" stroke-width="1.4" />
  <rect x="40" y="254" width="76" height="20" rx="5" fill="#0B1B30" stroke="{status_color}" stroke-width="1.2" />
  <text x="78" y="268" text-anchor="middle" fill="{status_color}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700">{last_status}</text>
  <text x="128" y="269" fill="#E6F4FF" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12.5">@{last_user}: {last_summary}</text>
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
