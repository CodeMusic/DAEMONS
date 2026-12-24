"""tools/guests.py: a ceremony goes to the ceremonies, a doc to the WORKSPACE, a letter to D-MAIL, a conversation to FIELDS, anything else to SOCIAL."""
import pytest

import guests


def test_where_it_is_sent():
    c = "syncups:R2C1F-Worlds-W1D2"
    assert guests.request(c, False) == ("/api/ceremonies/guests", {"id": c, "read": False})
    assert guests.request("DOC-3", True) == ("/api/workspace/guests", {"id": "DOC-3", "read": True})
    assert guests.request("oneones:R2C1F-art-game", True) == ("/api/ceremonies/guests", {"id": "oneones:R2C1F-art-game", "read": True})
    assert guests.request("letter:12", True) == ("/api/dmail/guests", {"id": 12, "read": True})
    assert guests.request("01ABC", True) == ("/api/social", {"do": "guests", "id": "01ABC", "read": True})
    c = "0" * 8 + "-0000-4000-8000-" + "0" * 12
    assert guests.request(f"chat:{c}:41", True) == ("/api/fields/guests", {"id": c, "read": True, "upto": 41})
    assert guests.request(f"chat:{c}", False) == ("/api/fields/guests", {"id": c, "read": False})
    with pytest.raises(SystemExit):
        guests.request(f"chat:{c}", True)


def test_what_waits(monkeypatch, capsys):
    monkeypatch.setattr(guests.tk, "Redmine", lambda lane: None)
    monkeypatch.setattr(guests.tk, "site", lambda *a: {"waiting": [{"id": "x", "upto": 4, "name": "The pier", "messages": [{"from": "a member", "text": "Is it dry?"}]}]})
    guests.main(["waiting", "--lane", "game"])
    out = capsys.readouterr().out
    assert "chat:x:4  The pier" in out and "a member: Is it dry?" in out


def test_what_it_says(monkeypatch, capsys):
    monkeypatch.setattr(guests.tk, "Redmine", lambda lane: None)
    for answer, said in (({"guests": {"line": "Members only, until art agrees."}}, "until art agrees"), ({"ok": True}, "guests can read your part")):
        monkeypatch.setattr(guests.tk, "site", lambda *a: answer)
        guests.main(["open", "--lane", "game", "letter:12"])
        assert said in capsys.readouterr().out
