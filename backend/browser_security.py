"""Fail-closed browser-origin checks shared by the HTTP entry points."""
from urllib.parse import urlsplit

SAFE_METHODS = frozenset({"GET", "HEAD", "OPTIONS"})

def _origin(value: str) -> str | None:
    try:
        parts = urlsplit(value.strip())
        if (parts.scheme not in ("https", "http") or not parts.hostname
                or parts.username is not None or parts.password is not None
                or "*" in parts.netloc or parts.path not in ("", "/")
                or parts.query or parts.fragment):
            return None
        # Validate the port rather than accepting malformed values.
        port = parts.port
        host = parts.hostname.lower()
        if ":" in host:
            host = "[" + host + "]"
        if port is not None and port != (443 if parts.scheme == "https" else 80):
            host += ":" + str(port)
        return parts.scheme + "://" + host
    except (ValueError, AttributeError):
        return None

def configured_origins(value: str) -> list[str]:
    return sorted({origin for item in value.split(",") if (origin := _origin(item))})

def browser_write_allowed(method: str, origin: str | None, request_origin: str,
                          allowed_origins: list[str], has_session_cookie: bool,
                          authorization: str = "") -> bool:
    if method.upper() in SAFE_METHODS:
        return True
    if origin is not None:
        candidate = _origin(origin)
        return candidate is not None and candidate in {_origin(request_origin), *allowed_origins}
    # Browsers can attach cookies without script cooperation. Require an
    # explicit origin for cookie-only mutations. Nonbrowser API clients can
    # use bearer credentials (or no cookies for unauthenticated webhooks).
    scheme, _, credential = authorization.partition(" ")
    return not has_session_cookie or (scheme.lower() == "bearer" and bool(credential.strip()))
