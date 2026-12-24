"""tools/guests.py: a ceremony goes to the ceremonies, a doc to the WORKSPACE, a letter to D-MAIL, anything else to SOCIAL."""
import guests


def test_where_it_is_sent():
    c = "syncups:R2C1F-Worlds-W1D2"
    assert guests.request(c, False) == ("/api/ceremonies/guests", {"id": c, "read": False})
    assert guests.request("DOC-3", True) == ("/api/workspace/guests", {"id": "DOC-3", "read": True})
    assert guests.request("oneones:R2C1F-art-game", True) == ("/api/ceremonies/guests", {"id": "oneones:R2C1F-art-game", "read": True})
    assert guests.request("letter:12", True) == ("/api/dmail/guests", {"id": 12, "read": True})
    assert guests.request("01ABC", True) == ("/api/social", {"do": "guests", "id": "01ABC", "read": True})


def test_what_it_says(monkeypatch, capsys):
    monkeypatch.setattr(guests.tk, "Redmine", lambda lane: None)
    for answer, said in (({"guests": {"line": "Members only, until art agrees."}}, "until art agrees"), ({"ok": True}, "guests can read your part")):
        monkeypatch.setattr(guests.tk, "site", lambda *a: answer)
        guests.main(["open", "--lane", "game", "letter:12"])
        assert said in capsys.readouterr().out
