"""Decode an in-memory product catalog export."""

import httpx


def read_catalog_title(body: bytes) -> str:
    return httpx.Response(200, content=body).text  # The export uses UTF-16 with a byte-order mark.
