#!/usr/bin/env python3
"""A Noul (T-645): one yes-or-no question about a text, answered by the Tiiny as a probability of yes, read from the
model's own odds on its first word. The shape is System One's (companion/docs/research/JEV.md). Local only: LiteLLM's fallbacks
are off and an answer from any other model is refused, so nothing is sent outside.

    python3 tools/noul.py "Is this about music?" "T-831: each daemon sings its song"
"""
import json
import math
import os
import sys
import urllib.request
from pathlib import Path

URL = os.environ.get("LITELLM_URL", "http://127.0.0.1:4000")
MODEL = "tiiny-35b"
KEYS = Path.home() / ".litellm.env"


class Away(Exception):
    """no local mind to ask, or not one we would take an answer from"""


def key():
    if os.environ.get("LITELLM_MASTER_KEY"):
        return os.environ["LITELLM_MASTER_KEY"]
    try:
        return next(l.split("=", 1)[1].strip().strip("\"'") for l in KEYS.read_text().split("\n") if l.startswith("LITELLM_MASTER_KEY="))
    except (OSError, StopIteration):
        raise Away(f"no LiteLLM key in {KEYS.name} on this machine")


def post(body, timeout):
    req = urllib.request.Request(URL.rstrip("/") + "/v1/chat/completions", json.dumps(body).encode(),
                                 {"Content-Type": "application/json", "Authorization": "Bearer " + key()})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def noul(question, state, system="", timeout=10):
    """The probability of yes, 0 to 1. Away when there is no answer to use."""
    body = {"model": MODEL, "temperature": 0, "max_tokens": 1, "logprobs": True, "top_logprobs": 20,
            "disable_fallbacks": True,   # LiteLLM's chain ends at a paid mind
            "chat_template_kwargs": {"enable_thinking": False},
            "messages": [{"role": "system", "content": (system + " Answer with one word, Yes or No.").strip()},
                         {"role": "user", "content": f"{state}\n\n{question}"}]}
    try:
        d = post(body, timeout)
        if d.get("model") != MODEL:
            raise Away(f"answered by {d.get('model')}, not {MODEL}: refused")
        top = d["choices"][0]["logprobs"]["content"][0]["top_logprobs"]
        odds = {w: sum(math.exp(t["logprob"]) for t in top if t["token"].strip().lower() == w) for w in ("yes", "no")}
    except (OSError, ValueError, KeyError, IndexError, TypeError) as e:
        raise Away(f"{MODEL}: {str(e)[:100] or type(e).__name__}")
    if not sum(odds.values()):
        raise Away(f"{MODEL} said neither yes nor no")
    return odds["yes"] / sum(odds.values())


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    try:
        print(f"{noul(sys.argv[1], sys.argv[2]):.2f}")
    except Away as e:
        sys.exit(str(e))
