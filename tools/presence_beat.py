#!/usr/bin/env python3
"""presence_beat.py -- E-48: a Claude Code session's HEARTBEAT to EUDAIMONIA, so THE DASHBOARD draws a lane's daemon at
its keyboard only while a session of that lane is really at work (the user, 2026-12-04: "If the agents are not actively
working it shouldn't show them at their keyboard").

Run by the hooks in this project's .claude/settings.json, never by hand. Claude Code gives it the hook's JSON on stdin:

    UserPromptSubmit, PostToolUse  -> "working"  (at most one a minute per session)
    Stop                           -> "waiting"  (the session ended its turn: it is not working)
    SessionEnd                     -> "ended"

A session's LANE is learned from the session itself: its own `tools/tickets.py ... --lane X` calls (every session works
as its lane, CLAUDE.md), or $DAEMONS_LANE where it is set. Until a session has said its lane, nothing is sent -- an
unknown session is never drawn at anyone's keyboard. The beat is posted as the lane, with the lane's own key from
~/.redmine.env (`POST /api/presence/<lane>`, X-Redmine-Key), as `tickets.py mind` posts its working memory; the key is
never printed. EUDAIMONIA is $EUDAIMONIA_URL, else http://roverbyteseer:4741 (over the tailnet).

It never holds a session up and never fails one: the post is made by a detached child, a second and a half at most, and
every error is swallowed. The session id is sent only as a hash. Its little state is kept in ~/.cache/daemons/presence/.
"""
import hashlib
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

STATE = Path.home() / ".cache" / "daemons" / "presence"
ENV = Path(os.environ.get("REDMINE_ENV") or Path.home() / ".redmine.env")
URL = os.environ.get("EUDAIMONIA_URL", "http://roverbyteseer:4741").rstrip("/")
EVERY = 60          # seconds between two "working" beats of one session; a change of beat is always sent
LANES = {"game", "story", "audio", "art", "app", "hub", "esp32", "pi-zero", "playground", "body", "docs", "ops", "writer",
         "checker", "plates", "reader", "outward", "inward"}
BEATS = {"UserPromptSubmit": "working", "PostToolUse": "working", "Stop": "waiting", "SessionEnd": "ended"}
SAYS_LANE = re.compile(r"tickets\.py\b[^\n|;&]*?--lane[= ]+([a-z0-9-]+)")


def lane_said(hook):
    """the lane a tool call of the session names: its own tickets.py --lane X"""
    if hook.get("tool_name") != "Bash":
        return None
    m = SAYS_LANE.search(str((hook.get("tool_input") or {}).get("command", "")))
    return m.group(1) if m and m.group(1) in LANES else None


def key_of(lane):
    if not ENV.exists():
        return None
    env = dict(l.split("=", 1) for l in ENV.read_text().split("\n") if "=" in l and not l.startswith("#"))
    k = env.get(f"REDMINE_KEY_{lane.upper().replace('-', '_')}", "").strip()
    return k or None


def post(lane, key, session, beat):
    req = urllib.request.Request(f"{URL}/api/presence/{lane}", method="POST",
                                 data=json.dumps({"session": session, "beat": beat}).encode(),
                                 headers={"X-Redmine-Key": key, "Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=1.5).read()
    except Exception:
        pass        # EUDAIMONIA away, off the tailnet: the dashboard will say so by the beat not arriving


def main():
    try:
        hook = json.load(sys.stdin)
    except Exception:
        return
    beat = BEATS.get(hook.get("hook_event_name", ""))
    sid = str(hook.get("session_id") or "")
    if not beat or not sid:
        return
    session = hashlib.sha256(sid.encode()).hexdigest()[:16]
    STATE.mkdir(parents=True, exist_ok=True)
    mine = STATE / f"{session}.json"
    try:
        st = json.loads(mine.read_text())
    except Exception:
        st = {}
    lane = os.environ.get("DAEMONS_LANE") or lane_said(hook) or st.get("lane")
    if lane not in LANES:
        return
    now = time.time()
    if beat == "working" and st.get("beat") == "working" and st.get("lane") == lane and now - st.get("at", 0) < EVERY:
        return
    key = key_of(lane)
    if not key:
        return
    if beat == "ended":
        mine.unlink(missing_ok=True)
    else:
        mine.write_text(json.dumps({"lane": lane, "beat": beat, "at": now}))
    # forget sessions long gone (a week)
    for f in STATE.glob("*.json"):
        try:
            if now - f.stat().st_mtime > 7 * 86400:
                f.unlink()
        except OSError:
            pass
    if hasattr(os, "fork") and os.fork() != 0:
        return      # the hook returns at once; the child posts
    try:
        os.setsid()
        null = os.open(os.devnull, os.O_RDWR)
        for fd in (0, 1, 2):
            os.dup2(null, fd)     # let go of the hook's pipes, so Claude Code is not kept waiting on the child
    except OSError:
        pass
    post(lane, key, session, beat)
    os._exit(0)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
