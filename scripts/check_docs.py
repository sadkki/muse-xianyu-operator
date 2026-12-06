"""Check bilingual docs: pairs exist, language-switch links present, relative links resolve, fences balanced.

Run as: python3 scripts/check_docs.py (no shebang on purpose, so the check
behaves the same regardless of the file's executable bit).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAIRS = [
    ("README.md", "README.zh-CN.md"),
]
for en in sorted((ROOT / "docs" / "en").glob("*.md")):
    PAIRS.append((f"docs/en/{en.name}", f"docs/zh-CN/{en.name}"))


def links(text: str) -> list[str]:
    return re.findall(r"\[[^\]]*\]\(([^)]+)\)", text)


def main() -> int:
    errors: list[str] = []
    for en_rel, zh_rel in PAIRS:
        en, zh = ROOT / en_rel, ROOT / zh_rel
        if not en.exists():
            errors.append(f"missing {en_rel}")
            continue
        if not zh.exists():
            errors.append(f"missing pair {zh_rel} for {en_rel}")
            continue
        for path, other in ((en, zh.name), (zh, en.name)):
            text = path.read_text(encoding="utf-8")
            if other not in text:
                errors.append(f"{path.relative_to(ROOT)}: no language-switch link to {other}")
            if text.count("```") % 2:
                errors.append(f"{path.relative_to(ROOT)}: unbalanced code fences")
            for target in links(text):
                if target.startswith(("http://", "https://", "#", "mailto:")):
                    continue
                dest = (path.parent / target.split("#")[0]).resolve()
                if not dest.exists():
                    errors.append(f"{path.relative_to(ROOT)}: broken link {target}")
    if errors:
        print("DOC CHECK FAILED")
        for e in errors:
            print(" -", e)
        return 1
    print(f"DOC CHECK OK: {len(PAIRS)} bilingual pairs, links and fences verified")
    return 0


if __name__ == "__main__":
    sys.exit(main())
