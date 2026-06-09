"""WeSender API client voor Python."""
from __future__ import annotations
import json
import urllib.request
import urllib.error
from typing import Any


class WesenderError(Exception):
    def __init__(self, message: str, status: int) -> None:
        super().__init__(message)
        self.status = status


class _Resource:
    def __init__(self, client: "Wesender") -> None:
        self._c = client


class EmailsResource(_Resource):
    def send(self, **kwargs: Any) -> dict:
        return self._c._post("/emails", kwargs)

    def send_batch(self, emails: list[dict]) -> list[dict]:
        return self._c._post("/emails/batch", {"emails": emails})["data"]

    def get(self, email_id: str) -> dict:
        return self._c._get(f"/emails/{email_id}")

    def list(self, limit: int = 50) -> list[dict]:
        return self._c._get(f"/emails?limit={limit}")["data"]


class DomainsResource(_Resource):
    def list(self) -> list[dict]:
        return self._c._get("/domains")["data"]

    def create(self, domain: str) -> dict:
        return self._c._post("/domains", {"domain": domain})

    def delete(self, domain_id: str) -> dict:
        return self._c._delete(f"/domains/{domain_id}")

    def verify(self, domain_id: str) -> dict:
        return self._c._post(f"/domains/{domain_id}/verify", {})


class WebhooksResource(_Resource):
    def list(self) -> list[dict]:
        return self._c._get("/webhooks")["data"]

    def create(self, url: str, events: list[str]) -> dict:
        return self._c._post("/webhooks", {"url": url, "events": events})

    def delete(self, webhook_id: str) -> dict:
        return self._c._delete(f"/webhooks/{webhook_id}")


class Wesender:
    BASE_URL = "https://api.wesender.nl"

    def __init__(self, api_key: str, base_url: str | None = None) -> None:
        if not api_key:
            raise ValueError("api_key is verplicht")
        self._api_key = api_key
        self._base_url = base_url or self.BASE_URL
        self.emails   = EmailsResource(self)
        self.domains  = DomainsResource(self)
        self.webhooks = WebhooksResource(self)

    def _request(self, method: str, path: str, body: dict | None = None) -> Any:
        url  = self._base_url + path
        data = json.dumps(body).encode() if body is not None else None
        req  = urllib.request.Request(
            url, data=data, method=method,
            headers={
                "Authorization":  f"Bearer {self._api_key}",
                "Content-Type":   "application/json",
                "User-Agent":     "wesender-python/1.0.0",
            },
        )
        try:
            with urllib.request.urlopen(req) as res:
                return json.loads(res.read())
        except urllib.error.HTTPError as e:
            body = json.loads(e.read()).get("error", str(e))
            raise WesenderError(body, e.code) from e

    def _get(self, path: str)               -> Any: return self._request("GET",    path)
    def _post(self, path: str, body: dict)  -> Any: return self._request("POST",   path, body)
    def _delete(self, path: str)            -> Any: return self._request("DELETE", path)
