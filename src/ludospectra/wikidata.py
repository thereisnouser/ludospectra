from urllib.parse import urlencode
from urllib.request import Request, urlopen

ENDPOINT = "https://query-next.wikidata.org/sparql"
USER_AGENT = "LudoSpectra/0.1.0 (https://github.com/thereisnouser/ludospectra)"


def fetch_sparql(query: str, *, timeout: float = 90.0) -> bytes:
    """Fetch the original SPARQL JSON response."""
    params = urlencode({"query": query})
    request = Request(
        f"{ENDPOINT}?{params}",
        headers={
            "Accept": "application/sparql-results+json",
            "User-Agent": USER_AGENT,
        },
        method="GET",
    )
    with urlopen(request, timeout=timeout) as response:
        return response.read()
