from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

from ludospectra.wikidata import ENDPOINT, fetch_sparql


def test_fetch_sparql_preserves_response() -> None:
    query = "SELECT * WHERE {} LIMIT 1"
    payload = b'{"head":{},"results":{"bindings":[]}}'

    with patch("ludospectra.wikidata.urlopen") as mock_open:
        mock_open.return_value.__enter__.return_value.read.return_value = payload
        assert fetch_sparql(query) == payload

    request = mock_open.call_args.args[0]
    assert request.full_url.startswith(f"{ENDPOINT}?")
    assert parse_qs(urlsplit(request.full_url).query) == {"query": [query]}
    assert request.get_method() == "GET"
    assert request.get_header("Accept") == "application/sparql-results+json"
    assert mock_open.call_args.kwargs == {"timeout": 90.0}
