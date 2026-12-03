"""Offline JWT regression tests. No database or network required."""
import os
import sys
from pathlib import Path
from datetime import datetime, timedelta, timezone
from unittest.mock import patch
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import auth

SECRET = "synthetic-regression-secret-not-for-production"
VALID = {"sub": "0123456789abcdef01234567", "type": "access",
         "exp": datetime.now(timezone.utc) + timedelta(minutes=30)}

def _signed(claims):
    return auth.jwt.encode(claims, SECRET, algorithm=auth.JWT_ALGORITHM)

@pytest.mark.parametrize("missing", ["sub", "exp", "type"])
def test_missing_required_claim_rejected(missing):
    claims = {k: v for k, v in VALID.items() if k != missing}
    with patch.dict(os.environ, {"JWT_SECRET": SECRET}), pytest.raises(auth.jwt.InvalidTokenError):
        auth.decode_token(_signed(claims))

@pytest.mark.parametrize("overrides", [{"sub": ""}, {"type": "admin"},
    {"exp": datetime.now(timezone.utc) - timedelta(minutes=1)}])
def test_invalid_claim_rejected(overrides):
    with patch.dict(os.environ, {"JWT_SECRET": SECRET}), pytest.raises(auth.jwt.InvalidTokenError):
        auth.decode_token(_signed({**VALID, **overrides}))

def test_issued_access_and_refresh_still_decode():
    with patch.dict(os.environ, {"JWT_SECRET": SECRET}):
        for token, kind in [(auth.create_access_token(VALID["sub"], "synthetic@example.com"), "access"),
                            (auth.create_refresh_token(VALID["sub"]), "refresh")]:
            assert auth.decode_token(token)["type"] == kind
