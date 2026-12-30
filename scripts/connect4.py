#!/usr/bin/env python3
"""Interactive Community Connect 4 engine for GitHub Profile README."""

from __future__ import annotations

import json
import os
import random
import re
import sys
import urllib.parse
from pathlib import Path

ROWS = 6
COLS = 7
REPO = "MostafaMattar1945/MostafaMattar1945"

ROOT = Path(__file__).resolve().parent.parent
STATE_PATH = ROOT / "data" / "connect4_state.json"
SVG_PATH = ROOT / "assets" / "connect4.svg"
README_PATH = ROOT / "README.md"

PLAYER_NAME = {1: "Blue", 2: "Gold"}
PLAYER_EMOJI = {1: "🔵", 2: "🟡"}


def load_state() -> dict:
    return json.loads(STATE_PATH.read_text(encoding="utf-8"))


def save_state(state: dict) -> None:
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")


def valid_cols(board: list[list[int]]) -> list[int]:
    return [c for c in range(COLS) if board[0][c] == 0]


def drop_row(board: list[list[int]], col: int) -> int | None:
    for r in range(ROWS - 1, -1, -1):
        if board[r][col] == 0:
            return r
    return None


def check_winner(board: list[list[int]], player: int) -> list[list[int]]:
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
    for r in range(ROWS):
        for c in range(COLS):
            if board[r][c] != player:
                continue
            for dr, dc in directions:
                cells = [[r + i * dr, c + i * dc] for i in range(4)]
                if all(
                    0 <= rr < ROWS and 0 <= cc < COLS and board[rr][cc] == player
                    for rr, cc in cells
                ):
                    return cells
    return []


def choose_bot_col(board: list[list[int]], bot_player: int) -> int | None:
    cols = valid_cols(board)
    if not cols:
        return None
    opp = 2 if bot_player == 1 else 1

    # 1. Take immediate winning move
    for c in cols:
        r = drop_row(board, c)
        assert r is not None
        board[r][c] = bot_player
        won = bool(check_winner(board, bot_player))
        board[r][c] = 0
        if won:
            return c

    # 2. Block opponent's immediate win
    for c in cols:
        r = drop_row(board, c)
        assert r is not None
        board[r][c] = opp
        opp_won = bool(check_winner(board, opp))
        board[r][c] = 0
        if opp_won:
            return c

    # 3. Prefer center columns
    preferred = [3, 2, 4, 1, 5, 0, 6]
    ranked = [c for c in preferred if c in cols]
    return ranked[0] if ranked else random.choice(cols)


def reset_game(state: dict) -> dict:
    return {
        "game_number": state.get("game_number", 1) + 1,
        "board": [[0] * COLS for _ in range(ROWS)],
        "turn": 1,
        "winner": 0,
        "winning_cells": [],
        "is_draw": False,
        "last_move": None,
        "moves": [],
        "leaderboard": state.get("leaderboard", {}),
    }


def apply_move(state: dict, col_zero: int, user: str) -> str:
    if state["winner"] or state["is_draw"]:
        return "This game has already finished! Click **New Game** on the profile to start the next round."

    if not (0 <= col_zero < COLS):
        return f"Invalid column `{col_zero + 1}`. Pick a column from 1 to 7."

    r = drop_row(state["board"], col_zero)
    if r is None:
        return f"Column **{col_zero + 1}** is full! Try another column."

    player = state["turn"]
    state["board"][r][col_zero] = player
    state["last_move"] = {"row": r, "col": col_zero, "player": player, "user": user}
    state["moves"].append({"col": col_zero + 1, "player": player, "user": user})
    state["moves"] = state["moves"][-10:]

    win_cells = check_winner(state["board"], player)
    if win_cells:
        state["winner"] = player
        state["winning_cells"] = win_cells
        if user != "Connect4Bot":
            lb = state.setdefault("leaderboard", {})
            lb[user] = lb.get(user, 0) + 1
        return f"{PLAYER_EMOJI[player]} **@{user}** dropped in column **{col_zero + 1}** and **WON Game #{state['game_number']}**!"

    if not valid_cols(state["board"]):
        state["is_draw"] = True
        return f"{PLAYER_EMOJI[player]} **@{user}** dropped in column **{col_zero + 1}** — Game #{state['game_number']} ended in a **draw**!"

    state["turn"] = 2 if player == 1 else 1
    return (
        f"{PLAYER_EMOJI[player]} **@{user}** dropped in column **{col_zero + 1}**! "
        f"Next up: {PLAYER_EMOJI[state['turn']]} **{PLAYER_NAME[state['turn']]}**."
    )


def render_svg(state: dict) -> str:
    cell = 58
    pad_x = 24
    pad_y = 44
    width = pad_x * 2 + COLS * cell
    height = pad_y + ROWS * cell + 24

    win_set = {tuple(pos) for pos in state.get("winning_cells", [])}
    last = state.get("last_move")
    last_pos = (last["row"], last["col"]) if last else None

    parts = [
        f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Interactive Connect 4 Board">',
        "  <defs>",
        '    <linearGradient id="boardBg" x1="0" y1="0" x2="0" y2="1">',
        '      <stop offset="0%" stop-color="#0B1B30" />',
        '      <stop offset="100%" stop-color="#061021" />',
        "    </linearGradient>",
        '    <radialGradient id="blueDisc" cx="35%" cy="30%" r="70%">',
        '      <stop offset="0%" stop-color="#6DD5FF" />',
        '      <stop offset="60%" stop-color="#2596FF" />',
        '      <stop offset="100%" stop-color="#0E4B8A" />',
        "    </radialGradient>",
        '    <radialGradient id="goldDisc" cx="35%" cy="30%" r="70%">',
        '      <stop offset="0%" stop-color="#FFE394" />',
        '      <stop offset="60%" stop-color="#E5B24C" />',
        '      <stop offset="100%" stop-color="#9A6E1C" />',
        "    </radialGradient>",
        "  </defs>",
        f'  <rect x="2" y="2" width="{width - 4}" height="{height - 4}" rx="16" fill="url(#boardBg)" stroke="#163A66" stroke-width="2" />',
    ]

    # Column labels 1..7
    for c in range(COLS):
        cx = pad_x + c * cell + cell // 2
        parts.append(
            f'  <text x="{cx}" y="28" text-anchor="middle" fill="#56CCFF" '
            f'font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="14" font-weight="700">{c + 1}</text>'
        )

    # Cells
    for r in range(ROWS):
        for c in range(COLS):
            cx = pad_x + c * cell + cell // 2
            cy = pad_y + r * cell + cell // 2
            val = state["board"][r][c]
            if val == 0:
                parts.append(
                    f'  <circle cx="{cx}" cy="{cy}" r="21" fill="#01041B" stroke="#163A66" stroke-width="1.5" />'
                )
            elif val == 1:
                parts.append(f'  <circle cx="{cx}" cy="{cy}" r="21" fill="url(#blueDisc)" />')
            else:
                parts.append(f'  <circle cx="{cx}" cy="{cy}" r="21" fill="url(#goldDisc)" />')

            if (r, c) in win_set:
                parts.append(
                    f'  <circle cx="{cx}" cy="{cy}" r="23.5" fill="none" stroke="#FFFFFF" stroke-width="3" />'
                )
            elif last_pos == (r, c):
                parts.append(
                    f'  <circle cx="{cx}" cy="{cy}" r="23.5" fill="none" stroke="#56CCFF" stroke-width="2" stroke-dasharray="4 3" />'
                )

    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def issue_link(title: str, label: str) -> str:
    body = "Just click 'Submit new issue' without editing the title. The README board updates automatically in ~15 seconds!"
    q = urllib.parse.urlencode({"title": title, "body": body})
    return f"[{label}](https://github.com/{REPO}/issues/new?{q})"


def render_readme_block(state: dict) -> str:
    game_num = state["game_number"]
    turn = state["turn"]
    winner = state["winner"]
    is_draw = state["is_draw"]

    if winner:
        status = f"🏆 **Game #{game_num} finished!** {PLAYER_EMOJI[winner]} **{PLAYER_NAME[winner]}** won! Click **{issue_link('connect4|reset', '🔄 Start New Game')}** to play again."
    elif is_draw:
        status = f"🤝 **Game #{game_num} ended in a draw!** Click **{issue_link('connect4|reset', '🔄 Start New Game')}** to play again."
    else:
        status = f"**Game #{game_num} in progress** · Turn: {PLAYER_EMOJI[turn]} **{PLAYER_NAME[turn]}** — click a column below to drop your piece!"

    open_cols = set(valid_cols(state["board"]))
    col_buttons = []
    for c in range(COLS):
        if winner or is_draw or c not in open_cols:
            col_buttons.append(f"` {c + 1} `")
        else:
            col_buttons.append(issue_link(f"connect4|drop|{c + 1}", f"**⬇ {c + 1}**"))

    actions_row = " · ".join(
        [
            issue_link("connect4|bot", "🤖 Let Bot Move") if not (winner or is_draw) else "`🤖 Bot Idle`",
            issue_link("connect4|reset", "🔄 New Game"),
        ]
    )

    recent_lines = []
    for m in reversed(state.get("moves", [])[-5:]):
        recent_lines.append(
            f"- {PLAYER_EMOJI[m['player']]} **@{m['user']}** dropped in column **{m['col']}**"
        )
    recent_md = "\n".join(recent_lines) if recent_lines else "- *No moves yet — make the first move!*"

    lb = state.get("leaderboard", {})
    if lb:
        top = sorted(lb.items(), key=lambda kv: (-kv[1], kv[0]))[:5]
        lb_md = " · ".join(f"**@{u}** ({w}W)" for u, w in top)
    else:
        lb_md = "*Be the first to win a game and claim #1!*"

    lines = [
        "<!-- CONNECT4:START -->",
        "<div align=\"center\">",
        "",
        status,
        "",
        "| " + " | ".join(col_buttons) + " |",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        "",
        f'<img src="./assets/connect4.svg?v={game_num}-{len(state.get("moves", []))}" alt="Interactive Community Connect 4 Board" width="460" />',
        "",
        actions_row,
        "",
        "</div>",
        "",
        "<details>",
        "<summary><strong>Recent Moves & Leaderboard</strong></summary>",
        "",
        "**Latest moves:**",
        recent_md,
        "",
        f"**Top Winners:** {lb_md}",
        "</details>",
        "<!-- CONNECT4:END -->",
    ]
    return "\n".join(lines)


def update_readme(state: dict) -> None:
    if not README_PATH.exists():
        return
    content = README_PATH.read_text(encoding="utf-8")
    block = render_readme_block(state)
    pattern = re.compile(r"<!-- CONNECT4:START -->.*?<!-- CONNECT4:END -->", re.DOTALL)
    if pattern.search(content):
        content = pattern.sub(block, content)
        README_PATH.write_text(content, encoding="utf-8")


def main() -> None:
    state = load_state()
    title = os.environ.get("ISSUE_TITLE", "").strip()
    user = os.environ.get("ISSUE_USER", "player").strip() or "player"

    msg = "Rendered Connect 4 board."
    if title.lower().startswith("connect4|"):
        parts = [p.strip().lower() for p in title.split("|")]
        action = parts[1] if len(parts) > 1 else ""
        if action == "drop" and len(parts) >= 3 and parts[2].isdigit():
            msg = apply_move(state, int(parts[2]) - 1, user)
        elif action == "bot":
            if state["winner"] or state["is_draw"]:
                msg = "Game is already over! Start a new game first."
            else:
                col = choose_bot_col(state["board"], state["turn"])
                if col is not None:
                    msg = apply_move(state, col, "Connect4Bot")
        elif action == "reset":
            state = reset_game(state)
            msg = f"🔄 Started **Game #{state['game_number']}**! {PLAYER_EMOJI[1]} **Blue** goes first."
        else:
            msg = "Unknown Connect 4 command. Use the links on the profile README!"

    save_state(state)
    SVG_PATH.parent.mkdir(parents=True, exist_ok=True)
    SVG_PATH.write_text(render_svg(state), encoding="utf-8")
    update_readme(state)
    print(msg)


if __name__ == "__main__":
    main()
