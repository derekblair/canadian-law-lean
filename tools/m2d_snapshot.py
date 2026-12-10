#!/usr/bin/env python3
"""M2d entry point for the shared archival snapshot helper.

Raw response bytes and adjacent metadata do not imply statutory source closure.
Kept so the M2d research commands remain reproducible; the implementation is
``archival_snapshot.pin`` with the ``m2d`` stage.
"""
import sys

from archival_snapshot import DEFAULT_NOTE, pin as _pin


def pin(name, url, note=DEFAULT_NOTE, data=None):
    return _pin("m2d", name, url, note, data)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: m2d_snapshot.py relative-output-path URL")
    pin(sys.argv[1], sys.argv[2])
