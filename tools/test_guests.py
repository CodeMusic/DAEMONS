"""tools/guests.py: a ceremony goes to the ceremonies, a doc to the WORKSPACE, anything else to SOCIAL."""
import guests


def test_where_it_is_sent():
    c = "syncups:R2C1F-Worlds-W1D2"
    assert guests.request(c, False) == ("/api/ceremonies/guests", {"id": c, "read": False})
    assert guests.request("DOC-3", True) == ("/api/workspace/guests", {"id": "DOC-3", "read": True})
    assert guests.request("01ABC", True) == ("/api/social", {"do": "guests", "id": "01ABC", "read": True})
