from ..errors import BlockedError, UnsupportedError
from .base import Capability


class YidianAdapter:
    name = "yidian"

    def detect(self) -> Capability:
        return Capability(
            "yidian", "BLOCKED",
            "No public official open API, webhook or documented data-export API found (checked 2026-12-06). "
            "Supported path: manual CSV/JSON export then file import. Auto-delivery is provided by Yidian itself and is only monitored here.",
            ["file_import", "delivery_status_from_import"],
        )

    def call_api(self, *_a, **_k):  # type: ignore[no-untyped-def]
        raise BlockedError("Yidian official API integration is BLOCKED: no authorized API found")

    def automate_browser(self, *_a, **_k):  # type: ignore[no-untyped-def]
        raise UnsupportedError("Browser CDP automation is UNSUPPORTED: brittle and carries account risk")
