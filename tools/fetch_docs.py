"""Fetch ServiceNow product documentation via the public Fluid Topics API.

The docs site (www.servicenow.com/docs) is a JavaScript app built on Fluid Topics.
Rendering it in a browser works, but the same content is served as clean HTML by
the portal's public API, which is faster and more reliable to harvest:

  GET /docs/api/khub/maps                                  -> all publications ("maps")
  GET /docs/api/khub/maps/{mapId}/pages                    -> table of contents
  GET /docs/api/khub/maps/{mapId}/topics/{contentId}/content -> topic HTML

Commands
  python -I tools/fetch_docs.py maps
      Write sources/maps.json: the release's en-US maps (bundle -> mapId).
  python -I tools/fetch_docs.py toc BUNDLE [BUNDLE ...]
      Write sources/toc/BUNDLE.tsv (depth, title, prettyUrl, contentId, breadcrumb).
  python -I tools/fetch_docs.py fetch LISTFILE
      LISTFILE lines: "BUNDLE<TAB>prettyUrl" (# comments allowed). Writes
      sources/raw/BUNDLE/<slug>.json for each topic and updates sources/manifest.json.
  python -I tools/fetch_docs.py parse HTMLFILE
      Debug: print the parsed JSON for a saved topic HTML file.

Release and locale are set by RELEASE / LOCALE below (one git branch per release).
Standard library only.
"""
from __future__ import annotations

import csv
import json
import re
import sys
import time
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

RELEASE = "brazil"
LOCALE = "en-US"
BASE = "https://www.servicenow.com/docs"
UA = "Mozilla/5.0 (compatible; snow-reference-builder/1.0)"
DELAY_S = 0.6  # be polite to the docs portal

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "sources"


# ---------------------------------------------------------------- http
def get(path: str, retries: int = 3) -> bytes:
    url = BASE + path
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            if attempt == retries - 1:
                raise
            print(f"  retry {attempt + 1} {url}: {e}", file=sys.stderr)
            time.sleep(2 * (attempt + 1))
    raise RuntimeError("unreachable")


def meta(m: dict, key: str) -> list[str]:
    for e in m.get("metadata", []):
        if e["key"] == key:
            return e["values"]
    return []


# ---------------------------------------------------------------- maps / toc
def cmd_maps() -> None:
    maps = json.loads(get("/api/khub/maps"))
    out = {}
    prefix = f"{RELEASE}-bundle-"
    suffix = f"-{LOCALE.lower()}"
    for m in maps:
        oid = (meta(m, "ft:originId") or [""])[0]
        if meta(m, "ft:locale") == [LOCALE] and oid.startswith(prefix) and oid.endswith(suffix):
            bundle = oid[len(prefix):-len(suffix)]
            out[bundle] = {"map_id": m["id"], "title": m["title"], "origin_id": oid,
                           "last_publication": (meta(m, "ft:lastPublication") or [None])[0]}
    SRC.mkdir(exist_ok=True)
    (SRC / "maps.json").write_text(json.dumps(dict(sorted(out.items())), indent=1), encoding="utf-8")
    print(f"{len(out)} {RELEASE} {LOCALE} maps -> sources/maps.json")


def load_maps() -> dict:
    p = SRC / "maps.json"
    if not p.exists():
        cmd_maps()
    return json.loads(p.read_text(encoding="utf-8"))


def cmd_toc(bundles: list[str]) -> None:
    maps = load_maps()
    (SRC / "toc").mkdir(parents=True, exist_ok=True)
    for b in bundles:
        mid = maps[b]["map_id"]
        d = json.loads(get(f"/api/khub/maps/{mid}/pages"))
        rows = []

        def walk(nodes, depth, crumbs):
            for n in nodes:
                rows.append([depth, n["title"], n["prettyUrl"], n["contentId"], " > ".join(crumbs)])
                walk(n.get("children", []), depth + 1, crumbs + [n["title"]])

        walk(d["paginatedToc"], 0, [])
        with open(SRC / "toc" / f"{b}.tsv", "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(["depth", "title", "pretty_url", "content_id", "breadcrumb"])
            w.writerows(rows)
        print(f"{b}: {len(rows)} topics -> sources/toc/{b}.tsv")
        time.sleep(DELAY_S)


# ---------------------------------------------------------------- html -> blocks
BLOCK_TAGS = {"h1", "h2", "h3", "h4", "h5", "h6", "p", "li", "dt", "dd", "pre", "figcaption", "caption", "title"}
VOID = {"br", "img", "hr", "input", "meta", "link", "col", "wbr"}


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("​", "").replace("\xa0", " ")).strip()


class TopicParser(HTMLParser):
    """Turn a Fluid Topics/DITA topic into ordered blocks + tables + links."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks: list[dict] = []
        self.links: list[dict] = []
        self.release = None
        self.updated = None
        self.stack: list[tuple[str, dict]] = []
        self.buf: list[str] | None = None  # current text block
        self.buf_tag = None
        self.buf_kind = None
        self.table_depth = 0
        self.table: dict | None = None
        self.row: list[str] | None = None
        self.cell: list[str] | None = None
        self.cell_span = 1
        self.skip_depth = 0  # inside page-details chrome
        self.meta_capture = None
        self.meta_text: list[str] = []
        self.link: dict | None = None
        self.in_pre = 0

    # -- helpers
    def _flush(self):
        if self.buf is not None:
            t = "".join(self.buf)
            t = t.strip("\n") if self.buf_tag == "pre" else norm(t)
            if t:
                kind = self.buf_kind or self.buf_tag
                blk = {"type": kind, "text": t}
                if self.buf_tag and self.buf_tag[0] == "h" and self.buf_tag[1:].isdigit():
                    blk = {"type": "h", "level": int(self.buf_tag[1]), "text": t}
                self.blocks.append(blk)
        self.buf, self.buf_tag, self.buf_kind = None, None, None

    def _text_target(self):
        if self.cell is not None:
            return self.cell
        return self.buf

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = a.get("class") or ""
        if tag not in VOID:
            self.stack.append((tag, a))
        if self.skip_depth:
            if tag not in VOID:
                self.skip_depth += 1
            if "version-name" in cls:
                self.meta_capture, self.meta_text = "release", []
            elif tag == "span" and self.stack and any("zDocsTopicPageDate" in (x[1].get("class") or "") for x in self.stack):
                self.meta_capture, self.meta_text = "updated", []
            return
        if "zDocsTopicPageDetails" in cls:
            self.skip_depth = 1
            return
        if tag == "br":
            t = self._text_target()
            if t is not None:
                t.append("\n" if self.in_pre else " ")
            return
        if tag == "img":
            alt = a.get("alt")
            t = self._text_target()
            if alt and t is not None:
                t.append(f" [image: {alt}] ")
            return
        # links: <a href> or Fluid Topics internal xref spans
        if tag == "a" and a.get("href") or (tag == "span" and "ft-internal-link" in cls):
            self.link = {"href": a.get("href"), "map_id": a.get("data-mapid"), "toc_id": a.get("data-tocid"),
                         "title": a.get("title"), "text": []}
        if tag == "table":
            self.table_depth += 1
            if self.table_depth == 1:
                self._flush()
                self.table = {"type": "table", "caption": "", "rows": [], "header_rows": 0}
            return
        if self.table_depth == 1:
            if tag == "tr":
                self.row = []
                self._row_is_head = any(x[0] == "thead" for x in self.stack)
            elif tag in ("td", "th") and self.row is not None:
                self.cell = []
                self.cell_span = int(a.get("colspan", "1") or 1)
            elif tag == "caption":
                self.cell = []
                self._in_caption = True
            elif self.cell is not None and tag in ("p", "li", "div", "dd", "dt"):
                if self.cell and not self.cell[-1].endswith(" "):
                    self.cell.append("; " if tag == "li" else " ")
            return
        if self.table_depth > 1:
            return
        if tag == "pre":
            self.in_pre += 1
        if tag in BLOCK_TAGS:
            self._flush()
            self.buf, self.buf_tag = [], tag
            if "note" in cls:
                self.buf_kind = "note"
        elif tag == "div" and ("note" in cls.split() or "notetitle" in cls):
            self._flush()
            self.buf, self.buf_tag, self.buf_kind = [], "div", "note"

    def handle_endtag(self, tag):
        # pop stack to matching tag
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break
        if self.skip_depth:
            if self.meta_capture and tag == "span":
                val = norm("".join(self.meta_text))
                if self.meta_capture == "release":
                    self.release = val
                else:
                    self.updated = val
                self.meta_capture = None
            self.skip_depth -= 1
            return
        if self.link is not None and tag in ("a", "span"):
            txt = norm("".join(self.link.pop("text")))
            self.link["text"] = txt
            if self.link.get("href") or self.link.get("toc_id"):
                self.links.append({k: v for k, v in self.link.items() if v})
            self.link = None
        if tag == "table":
            if self.table_depth == 1 and self.table is not None:
                if self.table["rows"]:
                    self.blocks.append(self.table)
                self.table = None
            self.table_depth -= 1
            return
        if self.table_depth == 1:
            if tag in ("td", "th") and self.cell is not None and self.row is not None:
                txt = norm("".join(self.cell)).strip("; ")
                self.row.append(txt)
                for _ in range(self.cell_span - 1):
                    self.row.append("")
                self.cell = None
            elif tag == "caption" and self.cell is not None:
                self.table["caption"] = norm("".join(self.cell))
                self.cell = None
            elif tag == "tr" and self.row is not None:
                if any(self.row):
                    self.table["rows"].append(self.row)
                    if getattr(self, "_row_is_head", False):
                        self.table["header_rows"] += 1
                self.row = None
            return
        if self.table_depth > 1:
            return
        if tag == "pre":
            self.in_pre -= 1
        if tag == self.buf_tag:
            self._flush()

    def handle_data(self, data):
        if self.skip_depth:
            if self.meta_capture:
                self.meta_text.append(data)
            return
        if self.link is not None:
            self.link["text"].append(data)
        t = self._text_target()
        if t is not None:
            t.append(data)
        elif self.table_depth == 0 and data.strip():
            # loose text (e.g. directly in <section>): open an implicit paragraph
            self.buf, self.buf_tag = [data], "p"

    def close(self):
        super().close()
        self._flush()


def parse_topic(html: str) -> dict:
    p = TopicParser()
    p.feed(html)
    p.close()
    # merge consecutive implicit paragraphs / drop exact dupes of neighbouring blocks
    blocks = []
    for b in p.blocks:
        if blocks and b == blocks[-1]:
            continue
        blocks.append(b)
    seen = set()
    links = []
    for l in p.links:
        key = (l.get("toc_id"), l.get("href"))
        if key not in seen:
            seen.add(key)
            links.append(l)
    return {"release": p.release, "updated": p.updated, "blocks": blocks, "links": links}


# ---------------------------------------------------------------- fetch topics
def toc_index(bundle: str) -> dict[str, dict]:
    p = SRC / "toc" / f"{bundle}.tsv"
    if not p.exists():
        cmd_toc([bundle])
    with open(p, encoding="utf-8") as f:
        return {r["pretty_url"]: r for r in csv.DictReader(f, delimiter="\t")}


def slug_for(pretty_url: str) -> str:
    s = pretty_url.rstrip("/").split("/")[-1]
    s = re.sub(r"\.html$", "", s).lower()
    return re.sub(r"[^a-z0-9_.-]+", "-", s)


def cmd_fetch(listfile: str, force: bool = False) -> None:
    maps = load_maps()
    manifest_p = SRC / "manifest.json"
    manifest = json.loads(manifest_p.read_text(encoding="utf-8")) if manifest_p.exists() else {}
    tocs: dict[str, dict] = {}
    wanted = []
    for line in Path(listfile).read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        bundle, url = [x.strip() for x in line.split("\t", 1)] if "\t" in line else line.split(None, 1)
        wanted.append((bundle, url.strip()))
    ok = miss = skip = 0
    for bundle, url in wanted:
        if bundle not in tocs:
            tocs[bundle] = toc_index(bundle)
        row = tocs[bundle].get(url)
        if not row:
            print(f"  NOT IN TOC: {bundle} {url}", file=sys.stderr)
            miss += 1
            continue
        slug = slug_for(url)
        out = SRC / "raw" / bundle / f"{slug}.json"
        if out.exists() and not force:
            skip += 1
            continue
        mid = maps[bundle]["map_id"]
        html = get(f"/api/khub/maps/{mid}/topics/{row['content_id']}/content").decode("utf-8", "replace")
        parsed = parse_topic(html)
        doc = {
            "title": row["title"],
            "url": BASE + url,
            "bundle": bundle,
            "map_id": mid,
            "content_id": row["content_id"],
            "breadcrumb": row["breadcrumb"],
            "release": parsed["release"],
            "updated": parsed["updated"],
            "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "blocks": parsed["blocks"],
            "links": parsed["links"],
        }
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(doc, indent=1, ensure_ascii=False), encoding="utf-8")
        manifest[f"{bundle}/{slug}"] = {k: doc[k] for k in ("title", "url", "release", "updated", "fetched_at")}
        ok += 1
        n_tables = sum(1 for b in doc["blocks"] if b["type"] == "table")
        print(f"  {bundle}/{slug}: {len(doc['blocks'])} blocks, {n_tables} tables, release={doc['release']}")
        time.sleep(DELAY_S)
    manifest_p.write_text(json.dumps(dict(sorted(manifest.items())), indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"fetched {ok}, skipped(existing) {skip}, missing {miss}")


def main(argv: list[str]) -> None:
    if not argv:
        print(__doc__)
        return
    cmd, *rest = argv
    if cmd == "maps":
        cmd_maps()
    elif cmd == "toc":
        cmd_toc(rest)
    elif cmd == "fetch":
        force = "--force" in rest
        cmd_fetch([r for r in rest if r != "--force"][0], force)
    elif cmd == "parse":
        print(json.dumps(parse_topic(Path(rest[0]).read_text(encoding="utf-8")), indent=1, ensure_ascii=False))
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
