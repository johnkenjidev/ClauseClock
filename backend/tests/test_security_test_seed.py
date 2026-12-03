"""Offline regression checks for the reserved QA identity."""
import os
import sys
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import auth

def test_legacy_test_identity_denied_by_default():
    with patch.dict(os.environ, {}, clear=True):
        assert auth.test_seed_password() is None
        assert not auth.account_allowed(auth.TEST_SEED_EMAIL)
        assert not auth.account_allowed(auth.TEST_SEED_EMAIL.upper())
        assert auth.account_allowed("customer@example.test")

def test_test_seed_cannot_be_enabled_on_production_database():
    with patch.dict(os.environ, {
        "CLAUSECLOCK_ENABLE_TEST_SEED": "1", "APP_ENV": "test", "DB_NAME": "production",
        "CLAUSECLOCK_TEST_SEED_PASSWORD": "synthetic-long-qa-only-password"
    }, clear=True):
        assert auth.test_seed_password() is None
        assert not auth.account_allowed(auth.TEST_SEED_EMAIL)

def test_no_seed_with_short_or_missing_password():
    with patch.dict(os.environ, {
        "CLAUSECLOCK_ENABLE_TEST_SEED": "1", "APP_ENV": "test", "DB_NAME": "clauseclock_test"
    }, clear=True):
        assert auth.test_seed_password() is None
        os.environ["CLAUSECLOCK_TEST_SEED_PASSWORD"] = "short"
        assert auth.test_seed_password() is None

def test_explicit_isolated_seed_opt_in():
    with patch.dict(os.environ, {
        "CLAUSECLOCK_ENABLE_TEST_SEED": "1", "APP_ENV": "test", "DB_NAME": "clauseclock_test",
        "CLAUSECLOCK_TEST_SEED_PASSWORD": "synthetic-long-qa-only-password"
    }, clear=True):
        assert auth.test_seed_password() is not None
        assert auth.account_allowed(auth.TEST_SEED_EMAIL)
