#!/usr/bin/env python3
"""核对题库里的资料链接是否存在。

两种用法：
  python scripts/check_links.py            # 联网逐个请求（HEAD，失败再 GET），列出打不开的链接
  python scripts/check_links.py --offline DOCS_DIR
      # 不联网：对照各文档的源码仓库检查页面是否存在。
      # DOCS_DIR 下需要有这些目录（git clone 下来即可，可只 sparse checkout 文档部分）：
      #   cpython(Doc/) fastapi(docs/en/docs) sqlalchemy(rel_2_0, doc/build) postgres(doc/src/sgml)
      #   mdn(files/en-us) owasp(cheatsheets) redis(content) mcp(docs) pgvector sdp(system-design-primer)
      # 识别不了的域名（论文、RFC、博客等）会单独列出，需要人工确认。
"""
from __future__ import annotations

import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\((https?://[^)\s]+)\)")


def links(md: Path) -> list[str]:
    return sorted(set(LINK.findall(md.read_text(encoding="utf-8"))))


def github_anchors(readme: Path) -> set[str]:
    out = set()
    for line in readme.read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            title = line.lstrip("#").strip().lower()
            slug = re.sub(r"[^\w\- ]", "", title).replace(" ", "-")
            out.add(slug)
    return out


def offline_check(url: str, d: Path) -> bool | None:
    u = url.split("#")[0]
    frag = url.split("#")[1] if "#" in url else None
    m = re.match(r"https://docs\.python\.org/3/(.+)\.html$", u)
    if m:
        return (d / "cpython/Doc" / (m.group(1) + ".rst")).exists()
    m = re.match(r"https://fastapi\.tiangolo\.com/(.*?)/?$", u)
    if m:
        p = d / "fastapi/docs/en/docs" / m.group(1)
        return p.with_suffix(".md").exists() or (p / "index.md").exists()
    m = re.match(r"https://docs\.sqlalchemy\.org/en/20/(.+)\.html$", u)
    if m:
        return (d / "sqlalchemy/doc/build" / (m.group(1) + ".rst")).exists()
    m = re.match(r"https://www\.postgresql\.org/docs/current/(.+)\.html$", u)
    if m:
        ids = set()
        for f in (d / "postgres/doc/src/sgml").rglob("*.sgml"):
            ids.update(re.findall(r'<(?:chapter|sect1|refentry|appendix|part|preface) id="([^"]+)"', f.read_text(errors="ignore")))
        return m.group(1) in ids
    m = re.match(r"https://developer\.mozilla\.org/en-US/docs/(.+)$", u)
    if m:
        return (d / "mdn/files/en-us" / m.group(1).lower() / "index.md").exists()
    m = re.match(r"https://cheatsheetseries\.owasp\.org/cheatsheets/(.+)\.html$", u)
    if m:
        return (d / "owasp/cheatsheets" / (m.group(1) + ".md")).exists()
    m = re.match(r"https://redis\.io/docs/latest/(.+?)/?$", u)
    if m:
        p = d / "redis/content" / m.group(1)
        return p.with_suffix(".md").exists() or (p / "_index.md").exists() or (p / "index.md").exists()
    m = re.match(r"https://modelcontextprotocol\.io/(specification/.+?)/?$", u)
    if m:
        p = d / "mcp/docs" / m.group(1)
        return p.with_suffix(".mdx").exists() or (p / "index.mdx").exists()
    if u == "https://github.com/pgvector/pgvector":
        return frag is None or frag in github_anchors(d / "pgvector/README.md")
    if u == "https://github.com/donnemartin/system-design-primer":
        return frag is None or frag in github_anchors(d / "sdp/README.md")
    return None


def online_check(url: str) -> bool:
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url.split("#")[0], method=method, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                if r.status < 400:
                    return True
        except Exception:
            continue
    return False


def main() -> int:
    files = [ROOT / "references/syllabus.md"]
    urls = sorted({u for f in files for u in links(f)})
    bad, unknown = [], []
    if len(sys.argv) >= 3 and sys.argv[1] == "--offline":
        d = Path(sys.argv[2])
        for u in urls:
            r = offline_check(u, d)
            if r is None:
                unknown.append(u)
            elif not r:
                bad.append(u)
    else:
        for u in urls:
            if not online_check(u):
                bad.append(u)
    print(f"共 {len(urls)} 个链接，失效 {len(bad)} 个，需人工确认 {len(unknown)} 个")
    for u in bad:
        print("  ✗", u)
    for u in unknown:
        print("  ?", u)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
