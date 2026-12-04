"""Loaders and constants for the public Wyscout event dataset (Pappalardo et al., 2019).

Coordinates are on a 0-100 x 0-100 pitch, with the team in possession always
attacking towards x = 100.
"""
from __future__ import annotations

import json
import math
import unicodedata
from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
WYSCOUT_DIR = REPO_ROOT / "data" / "wyscout"

BIG5 = ["England", "Spain", "Italy", "Germany", "France"]

# Wyscout tag ids
TAG_GOAL = 101
TAG_ASSIST = 301
TAG_KEY_PASS = 302
TAG_ACCURATE = 1801

# Pitch zones on the 0-100 grid
FINAL_THIRD_X = 200 / 3
BOX_X = 83.0
BOX_HALF_WIDTH = 18.0  # box spans y = 50 +/- 18 (approx.)


def _require(path: Path) -> Path:
    if not path.exists():
        raise FileNotFoundError(
            f"{path} not found. Run `bash scripts/download_data.sh` from the repo root first."
        )
    return path


def load_json(name: str):
    with open(_require(WYSCOUT_DIR / name), encoding="utf-8") as f:
        return json.load(f)


def load_events(country: str) -> list[dict]:
    """Raw event list for one competition, e.g. 'England'."""
    return load_json(f"events_{country}.json")


def load_matches(country: str) -> list[dict]:
    return load_json(f"matches_{country}.json")


def clean_name(s):
    """Wyscout names are stored with escaped unicode; normalise them for display."""
    if not isinstance(s, str):
        return s
    try:
        s = s.encode("latin-1").decode("unicode_escape")
    except (UnicodeEncodeError, UnicodeDecodeError):
        pass
    s = s.replace("­", "")  # soft hyphen
    return unicodedata.normalize("NFC", s)


def load_players() -> pd.DataFrame:
    rows = []
    for p in load_json("players.json"):
        pid = int(p["wyId"])
        name = p.get("shortName") or f"{p.get('firstName', '')} {p.get('lastName', '')}".strip()
        rows.append(
            {
                "playerId": pid,
                "playerName": clean_name(name) or f"Unknown {pid}",
                "roleName": (p.get("role") or {}).get("name"),
                "currentTeamId": p.get("currentTeamId"),
                "foot": p.get("foot"),
                "birthDate": p.get("birthDate"),
            }
        )
    return pd.DataFrame(rows)


def load_teams() -> pd.DataFrame:
    return pd.DataFrame(
        [{"teamId": int(t["wyId"]), "teamName": clean_name(t["name"])} for t in load_json("teams.json")]
    )


def minutes_played(matches: list[dict]) -> pd.DataFrame:
    """Minutes per player and match from line-ups and substitutions (90-minute matches).

    Red cards are not recorded in the line-up data, so a sent-off player is credited until 90'.
    """
    rows = []
    for m in matches:
        for team_id, team in m["teamsData"].items():
            form = team.get("formation") or {}
            subs = form.get("substitutions") or []
            if not isinstance(subs, list):
                subs = []
            off = {s["playerOut"]: s["minute"] for s in subs}
            on = {s["playerIn"]: s["minute"] for s in subs}
            for p in form.get("lineup") or []:
                rows.append((m["wyId"], int(team_id), p["playerId"], off.get(p["playerId"], 90)))
            for pid, minute in on.items():
                rows.append((m["wyId"], int(team_id), pid, max(off.get(pid, 90) - minute, 1)))
    return pd.DataFrame(rows, columns=["matchId", "teamId", "playerId", "minutes"])


def position(event: dict, i: int):
    """(x, y) of the i-th position of an event, or (None, None) if absent."""
    pos = event.get("positions") or []
    if len(pos) > i:
        return pos[i].get("x"), pos[i].get("y")
    return None, None


def tag_ids(event: dict) -> set[int]:
    return {int(t["id"]) for t in event.get("tags", []) if isinstance(t, dict) and "id" in t}


def in_final_third(x) -> bool:
    return x is not None and x >= FINAL_THIRD_X


def in_box(x, y) -> bool:
    return x is not None and y is not None and x >= BOX_X and abs(y - 50) <= BOX_HALF_WIDTH


def distance_xg(x, y) -> float:
    """Distance-based logistic xG proxy (the open dataset carries no xG values)."""
    if x is None or y is None:
        return 0.06
    dist = math.hypot(100 - x, abs(50 - y))
    return 1 / (1 + math.exp((dist - 20) / 6))
