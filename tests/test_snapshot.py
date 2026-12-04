import hashlib
import json
from pathlib import Path

import pytest

from ludospectra.snapshot import PILOT_QUERY, save_snapshot
from ludospectra.wikidata import ENDPOINT

RAW = (
    b'{"head":{"vars":["game","gameLabel","gameDescription","steamAppId"]},'
    b'"results":{"bindings":[{"game":{"type":"uri","value":"urn:example"}}]}}\n'
)


def test_save_snapshot(tmp_path: Path) -> None:
    directory = save_snapshot(RAW, PILOT_QUERY, tmp_path)
    manifest = json.loads((directory / "manifest.json").read_bytes())

    assert (directory / "response.json").read_bytes() == RAW
    assert (directory / "query.sparql").read_bytes() == PILOT_QUERY.encode("utf-8")
    assert manifest["row_count"] == 1
    assert manifest["snapshot_id"] == directory.name
    assert manifest["response_size_bytes"] == len(RAW)
    assert manifest["response_sha256"] == hashlib.sha256(RAW).hexdigest()
    assert manifest["query_sha256"] == hashlib.sha256(PILOT_QUERY.encode()).hexdigest()
    assert manifest["endpoint"] == ENDPOINT
    assert manifest["license"] == "CC0-1.0"


def test_snapshots_do_not_overwrite(tmp_path: Path) -> None:
    first = save_snapshot(RAW, PILOT_QUERY, tmp_path)
    second = save_snapshot(RAW, PILOT_QUERY, tmp_path)

    assert first != second
    assert (first / "response.json").read_bytes() == RAW


def test_invalid_response_is_not_saved(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="Invalid SPARQL response envelope"):
        save_snapshot(b'{"error":"unavailable"}', PILOT_QUERY, tmp_path)

    assert not list(tmp_path.iterdir())
