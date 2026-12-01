"""Unit tests for memory file timestamp formatting and exposure (#955)."""

from __future__ import annotations

from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from animama.app.services.user_memory_read_tools import (
    UserMemoryFileReference,
    _format_memory_timestamp,
    render_memory_file_references,
)


def test_format_memory_timestamp_uses_preferred_timezone():
    dt = datetime(2026, 11, 30, 22, 15, 0, tzinfo=timezone.utc)
    assert _format_memory_timestamp(dt, time_zone=ZoneInfo("Europe/Berlin")) == "2026-11-30T23:15:00+01:00"
    assert _format_memory_timestamp(dt) == "2026-11-30T22:15:00+00:00"
    assert _format_memory_timestamp(None) is None


def test_memory_reference_payload_and_map_include_timestamps():
    ref = UserMemoryFileReference(
        path="NOTES.md",
        description="Owner notes",
        created_at="2026-11-20T11:00:00+01:00",
        updated_at="2026-11-30T23:15:00+01:00",
    )
    payload = ref.to_payload()
    assert payload["created_at"] == "2026-11-20T11:00:00+01:00"
    assert payload["updated_at"] == "2026-11-30T23:15:00+01:00"
    rendered = render_memory_file_references([ref])
    assert "updated_at: 2026-11-30T23:15:00+01:00" in rendered
