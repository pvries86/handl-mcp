from functools import lru_cache
from pathlib import Path
from typing import Any

import httpx

from handl_mcp.config import get_api_base_url, get_api_token


class HandlClient:
    """Small wrapper around httpx so tool files stay focused on business logic."""

    def __init__(self, base_url: str, token: str) -> None:
        self._client = httpx.Client(
            base_url=base_url,
            headers={
                "Authorization": f"Bearer {token}",
                "x-api-key": token,
            },
            timeout=15.0,
        )

    def get(self, path: str, *, params: dict[str, Any] | None = None) -> Any:
        return self._request("GET", path, params=params)

    def post(self, path: str, *, json: dict[str, Any] | None = None) -> Any:
        return self._request("POST", path, json=json)

    def patch(self, path: str, *, json: dict[str, Any] | None = None) -> Any:
        return self._request("PATCH", path, json=json)

    def delete(self, path: str, *, params: dict[str, Any] | None = None) -> Any:
        return self._request("DELETE", path, params=params)

    def upload(self, path: str, file_path: Path, *, extra_fields: dict[str, str] | None = None) -> Any:
        # Handl expects uploads as multipart/form-data with a single "file" field.
        fields = extra_fields or {}
        with file_path.open("rb") as file_handle:
            response = self._client.post(
                path,
                data=fields,
                files={"file": (file_path.name, file_handle, _guess_content_type(file_path))},
            )
        return _read_response(response)

    def _request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: dict[str, Any] | None = None,
    ) -> Any:
        response = self._client.request(method, path, params=params, json=json)
        return _read_response(response)


@lru_cache(maxsize=1)
def get_client() -> HandlClient:
    """Create the API client once and reuse it across tool calls."""
    return HandlClient(
        base_url=get_api_base_url(),
        token=get_api_token(),
    )


def _read_response(response: httpx.Response) -> Any:
    try:
        response.raise_for_status()
    except httpx.HTTPStatusError as error:
        try:
            detail = response.json()
        except ValueError:
            detail = response.text
        raise RuntimeError(f"Handl error: {detail}") from error

    if response.status_code == 204 or not response.content:
        return None

    return response.json()


def _guess_content_type(file_path: Path) -> str:
    """Pick a sensible content type for common file uploads."""
    extension = file_path.suffix.lower()

    if extension == ".png":
        return "image/png"
    if extension in {".jpg", ".jpeg"}:
        return "image/jpeg"
    if extension == ".gif":
        return "image/gif"
    if extension == ".pdf":
        return "application/pdf"
    if extension == ".msg":
        return "application/vnd.ms-outlook"
    if extension == ".txt":
        return "text/plain"

    return "application/octet-stream"
