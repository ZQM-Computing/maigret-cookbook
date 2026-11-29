#!/usr/bin/env python3
"""Normalize a Maigret site hit into a handle record.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"site":"example-forum","username":"alice","found":True}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    return {"site": data["site"], "handle": data.get("username", ""), "found": bool(data.get("found"))}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
