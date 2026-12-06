import hashlib
import hmac
import time

import httpx

from ..config import Settings
from ..errors import BlockedError
from .base import Capability


def sign(params: dict[str, str], app_secret: str, timestamp: str | None = None) -> str:
    """HMAC-SHA256 over sorted k=v pairs. Helper only; live API is NOT_RUN without credentials."""
    ts = timestamp or str(int(time.time()))
    base = "&".join(f"{k}={params[k]}" for k in sorted(params)) + f"&timestamp={ts}"
    return hmac.new(app_secret.encode(), base.encode(), hashlib.sha256).hexdigest()


class GuanjiaAdapter:
    name = "guanjia"

    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def detect(self) -> Capability:
        if not self.settings.guanjia_app_key or not self.settings.guanjia_app_secret:
            return Capability("guanjia", "BLOCKED", "appKey/appSecret not configured; live API NOT_RUN", [])
        return Capability("guanjia", "NOT_RUN", "credentials configured but live API not verified in this environment", ["product_list", "order_list"])

    def list_products(self) -> list[dict]:
        if not self.settings.guanjia_app_key or not self.settings.guanjia_app_secret:
            raise BlockedError("Guanjia credentials absent: status BLOCKED / live call NOT_RUN")
        params = {"appKey": self.settings.guanjia_app_key}
        headers = {"X-Sign": sign(params, self.settings.guanjia_app_secret)}
        with httpx.Client(timeout=15) as client:
            resp = client.get(f"{self.settings.guanjia_base_url}/api/open/product/list", params=params, headers=headers)
            resp.raise_for_status()
            data = resp.json()
        return data if isinstance(data, list) else [data]
