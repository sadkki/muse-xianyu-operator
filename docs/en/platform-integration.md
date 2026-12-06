[简体中文](../zh-CN/platform-integration.md) | English

# Platform integration

## Yidian Assistant (ed.weeeg.com/ekadmin)

Modules observed in the backend include product lists, product creation, store configuration, auto-reply configuration, product collection, card/CDK management, and order lists. As of 2026-12-06, web searches found no public official open API, webhook, or documented data-export API for Yidian Assistant.

- Official API integration: **BLOCKED** — no authorized API was found.
- Supported path in this project: export data manually, then import the CSV/JSON file locally (see the [Quickstart](quickstart.md)).
- Auto-delivery: Yidian already provides it. This project only monitors delivery status from imported data; it does not reimplement delivery.
- Browser/CDP automation of the Yidian backend: **UNSUPPORTED** in this project. It is brittle, tied to a fixed browser profile and operating system, and public forum reports link frequent logins and shared IPs to account risk.

## Xianyu Guanjia Open Platform

Third-party skill documentation describes a signed API (`appKey` / `appSecret`, HMAC-SHA256) with product and order endpoints under `/api/open/product/*` and `/api/open/order/*`. This was not verified live: no credentials were available.

- The signing helper is implemented and unit-tested with fake credentials.
- Without credentials, the adapter reports **BLOCKED** and raises `BlockedError` instead of calling the API.
- With credentials configured, the capability reports **NOT_RUN** until a live call has been verified.

## Reference project review

`sheen945/xianyu-service-publish` was reviewed from its README and file listing only. It is a WorkBuddy / Claude Code skill that drives the Yidian backend through Chrome CDP on port 9222 with a fixed Chrome profile, with modes for publishing, product management, configuration, replies, collection, cards, and order statistics. The repository root has no LICENSE file, so no reuse rights were assumed and no code was copied. Its many probe/fix scripts and hard-coded Windows paths indicate brittle DOM automation. Platform-risk notes in its README were paraphrased, in our own wording, in [Compliance](compliance.md).
