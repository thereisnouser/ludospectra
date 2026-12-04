import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path
from uuid import uuid4

from ludospectra.wikidata import ENDPOINT, fetch_sparql

PILOT_QUERY = """SELECT ?game ?gameLabel ?gameDescription ?steamAppId
WHERE {
  ?game wdt:P31 wd:Q7889 ;
        wdt:P1733 ?steamAppId .

  SERVICE wikibase:label {
    bd:serviceParam wikibase:language "en" .
  }
}
LIMIT 20
"""
EXPECTED_FIELDS = {"game", "gameLabel", "gameDescription", "steamAppId"}


def save_snapshot(raw: bytes, query: str, root: Path) -> Path:
    """Persist a validated response envelope and its provenance."""
    payload = json.loads(raw)
    try:
        fields = payload["head"]["vars"]
        rows = payload["results"]["bindings"]
    except (KeyError, TypeError) as exc:
        raise ValueError("Invalid SPARQL response envelope") from exc

    if not isinstance(fields, list) or not all(
        isinstance(field, str) for field in fields
    ):
        raise ValueError("Invalid SPARQL variables")
    if not EXPECTED_FIELDS.issubset(fields):
        raise ValueError("Missing expected SPARQL variables")
    if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
        raise ValueError("Invalid SPARQL bindings")

    now = datetime.now(UTC)
    snapshot_id = f"{now:%Y%m%dT%H%M%SZ}-{uuid4().hex}"
    directory = root / snapshot_id
    query_bytes = query.encode("utf-8")
    manifest = {
        "schema_version": 1,
        "snapshot_id": snapshot_id,
        "source": "wikidata",
        "endpoint": ENDPOINT,
        "license": "CC0-1.0",
        "license_url": "https://www.wikidata.org/wiki/Wikidata:Licensing",
        "captured_at": now.isoformat(),
        "row_count": len(rows),
        "response_size_bytes": len(raw),
        "response_sha256": hashlib.sha256(raw).hexdigest(),
        "query_sha256": hashlib.sha256(query_bytes).hexdigest(),
    }

    directory.mkdir(parents=True, exist_ok=False)
    (directory / "response.json").write_bytes(raw)
    (directory / "query.sparql").write_bytes(query_bytes)
    (directory / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    return directory


if __name__ == "__main__":
    raw = fetch_sparql(PILOT_QUERY)
    print(save_snapshot(raw, PILOT_QUERY, Path("data/raw/wikidata")))
