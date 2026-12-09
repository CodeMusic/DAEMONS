#!/usr/bin/env python3
"""Prints the caretaker's waiting warnings (tools/caretaker.py), then forgets them. Hermes runs its copy of this
(~/.hermes/scripts/) every quarter hour and sends what it prints to the user; when it prints nothing, nothing is sent."""
from pathlib import Path

for f in sorted((Path.home() / ".daemons" / "caretaker" / "alerts").glob("*.txt")):
    print(f.read_text().strip())
    f.unlink()
