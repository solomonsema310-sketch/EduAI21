from __future__ import annotations

import os
import sys

_THIS_API_DIR = os.path.dirname(os.path.abspath(__file__))
_ROOT_DIR = os.path.dirname(_THIS_API_DIR)
_BACKEND_DIR = os.path.join(_ROOT_DIR, "eduaI_ethiopia")
_BACKEND_API_DIR = os.path.join(_BACKEND_DIR, "api")

if _BACKEND_DIR not in sys.path:
    sys.path.insert(0, _BACKEND_DIR)

# When Vercel imports this file as `api.index`, Python caches the root `api/`
# folder as `sys.modules["api"]`. Extend its `__path__` so backend imports like
# `from api.middlewares...` and `from api.routes...` resolve cleanly.
_api_pkg = sys.modules.get("api")
if _api_pkg is not None:
    existing_paths = list(getattr(_api_pkg, "__path__", []))
    if _BACKEND_API_DIR not in existing_paths:
        _api_pkg.__path__ = [_BACKEND_API_DIR, *existing_paths, _THIS_API_DIR]

from main import app  # noqa: E402, F401

__all__ = ["app"]
