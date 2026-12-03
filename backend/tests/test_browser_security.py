"""Offline negative security tests for browser origins (no DB/network)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from browser_security import configured_origins, browser_write_allowed

API = "https://api.example.test"
FRONT = "https://studio.example.test"
ALLOW = [FRONT]

def test_explicit_origins_only():
    assert configured_origins("*, https://*.example.test, https://studio.example.test/, null, https://evil.example/path") == ALLOW

def test_cross_origin_mutation_denied():
    for origin in ("https://other.example.test", "null", FRONT + ".attacker.test"):
        assert not browser_write_allowed("POST", origin, API, ALLOW, True)
        assert not browser_write_allowed("DELETE", origin, API, ALLOW, False, "Bearer synthetic")

def test_trusted_frontend_and_same_origin_allowed():
    for origin in (API, FRONT):
        assert browser_write_allowed("PATCH", origin, API, ALLOW, True)

def test_originless_cookie_mutation_denied():
    assert not browser_write_allowed("POST", None, API, ALLOW, True)
    assert not browser_write_allowed("POST", None, API, ALLOW, True, "Basic abc")
    assert browser_write_allowed("POST", None, API, ALLOW, True, "Bearer synthetic")

def test_safe_reads_and_nonbrowser_webhooks_preserved():
    assert browser_write_allowed("GET", None, API, ALLOW, True)
    assert browser_write_allowed("POST", None, API, ALLOW, False)
