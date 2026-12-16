#!/usr/bin/env python3
"""Build compressed, book-sized offline Bible and commentary packs."""
import concurrent.futures
import gzip
import json
import os
import pathlib
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path("offline-library")
BOOKS = [
    ("GEN",50),("EXO",40),("LEV",27),("NUM",36),("DEU",34),("JOS",24),("JDG",21),("RUT",4),
    ("1SA",31),("2SA",24),("1KI",22),("2KI",25),("1CH",29),("2CH",36),("EZR",10),("NEH",13),
    ("EST",10),("JOB",42),("PSA",150),("PRO",31),("ECC",12),("SNG",8),("ISA",66),("JER",52),
    ("LAM",5),("EZK",48),("DAN",12),("HOS",14),("JOL",3),("AMO",9),("OBA",1),("JON",4),
    ("MIC",7),("NAM",3),("HAB",3),("ZEP",3),("HAG",2),("ZEC",14),("MAL",4),("MAT",28),
    ("MRK",16),("LUK",24),("JHN",21),("ACT",28),("ROM",16),("1CO",16),("2CO",13),("GAL",6),
    ("EPH",6),("PHP",4),("COL",4),("1TH",5),("2TH",3),("1TI",6),("2TI",4),("TIT",3),
    ("PHM",1),("HEB",13),("JAS",5),("1PE",5),("2PE",3),("1JN",5),("2JN",1),("3JN",1),("JUD",1),("REV",22)
]
BASE = "https://bible.helloao.org/api"

def get_json(url, attempts=5):
    for n in range(attempts):
        try:
            req = urllib.request.Request(url, headers={"User-Agent":"DailyWord365-offline-library-builder/1.0"})
            with urllib.request.urlopen(req, timeout=45) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return None
            if n == attempts - 1:
                raise
        except Exception:
            if n == attempts - 1:
                raise
        time.sleep(1.5 * (n + 1))

def write_pack(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt", encoding="utf-8", compresslevel=9) as stream:
        json.dump(payload, stream, ensure_ascii=False, separators=(",", ":"))

def extract_text(value):
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        return " ".join(extract_text(part) for part in value).strip()
    if isinstance(value, dict):
        return extract_text(value.get("text", value.get("content", "")))
    return ""

def has_paragraph_marker(value):
    if isinstance(value, dict):
        if value.get("type") == "line_break" or value.get("lineBreak") is True:
            return isinstance(value.get("paragraph"), str) and bool(value.get("paragraph").strip())
        return any(has_paragraph_marker(v) for v in value.values())
    if isinstance(value, list):
        return any(has_paragraph_marker(v) for v in value)
    return False

def resolve_bsb_id():
    data = get_json(f"{BASE}/available_translations.json")
    rows = data.get("translations", []) if isinstance(data, dict) else []
    for row in rows:
        if str(row.get("language", "")).lower() != "eng":
            continue
        hay = " ".join(str(row.get(k, "")) for k in ("id", "shortName", "englishName", "name")).lower()
        if "berean standard bible" in hay or str(row.get("shortName", "")).lower() == "bsb":
            return row.get("id")
    raise RuntimeError("Could not resolve the Berean Standard Bible structure source")

def parse_structure(content):
    result = {}
    heading = ""
    heading_pending = False
    paragraph_pending = True
    for item in content if isinstance(content, list) else []:
        if not isinstance(item, dict):
            continue
        kind = item.get("type")
        if kind in ("heading", "hebrew_subtitle"):
            value = extract_text(item.get("content", item.get("text", item.get("heading", ""))))
            if value:
                heading = value
                heading_pending = True
                paragraph_pending = True
            continue
        if kind == "line_break":
            if isinstance(item.get("paragraph"), str) and item["paragraph"].strip():
                paragraph_pending = True
            continue
        if kind != "verse":
            continue
        number = item.get("number")
        try:
            number = int(number)
        except (TypeError, ValueError):
            continue
        value = extract_text(item.get("content", item.get("text", ""))).strip()
        if not value:
            continue
        result[number] = {
            "paragraphStart": bool(paragraph_pending),
            "sectionHeading": heading if heading_pending else "",
        }
        heading_pending = False
        paragraph_pending = False
        if has_paragraph_marker(item.get("content", [])):
            paragraph_pending = True
    return result

def build_structure():
    translation_id = resolve_bsb_id()
    jobs = [(book, chapter) for book, count in BOOKS for chapter in range(1, count + 1)]
    structure = {book: {} for book, _ in BOOKS}
    print(f"Fetching sectional headings and paragraph structure from {translation_id}…", flush=True)
    def fetch(job):
        book, chapter = job
        return book, chapter, get_json(f"{BASE}/{translation_id}/{book}/{chapter}.json")
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
        futures = [pool.submit(fetch, job) for job in jobs]
        done = 0
        for future in concurrent.futures.as_completed(futures):
            book, chapter, data = future.result()
            content = (data or {}).get("chapter", {}).get("content", [])
            parsed = parse_structure(content)
            if parsed:
                structure[book][str(chapter)] = parsed
            done += 1
            if done % 100 == 0:
                print(f"Structure: {done}/{len(jobs)} chapters checked", flush=True)
    return structure

def build_bible(translation, structure):
    print(f"Fetching complete {translation} text from Bolls Life…", flush=True)
    url = f"https://bolls.life/static/translations/{translation}.json"
    rows = get_json(url)
    if not isinstance(rows, list) or not rows:
        raise RuntimeError(f"No complete Bible data returned for {translation}")
    grouped = {}
    for row in rows:
        book, chapter = str(row.get("book")), str(row.get("chapter"))
        grouped.setdefault(book, {}).setdefault(chapter, []).append({
            "verse": int(row.get("verse", 0)),
            "text": str(row.get("text", ""))
        })
    for book, _ in BOOKS:
        book_number = next(i + 1 for i, item in enumerate(BOOKS) if item[0] == book)
        chapters = grouped.get(str(book_number), {})
        for chapter, verses in chapters.items():
            metadata = structure.get(book, {}).get(str(chapter), {})
            for verse in verses:
                meta = metadata.get(int(verse["verse"]), {})
                verse["paragraphStart"] = bool(meta.get("paragraphStart", False))
                verse["sectionHeading"] = str(meta.get("sectionHeading", ""))
                verse["headingSource"] = (
                    "Berean Standard Bible sectional headings" if translation == "BSB"
                    else "BSB sectional headings used as structural guide"
                ) if verse["sectionHeading"] else ""
        if chapters:
            write_pack(ROOT / "bible" / translation / f"{book}.json.gz", chapters)
    print(f"{translation}: {len(rows):,} verses packaged with sectional structure.", flush=True)

def fetch_commentary_chapter(args):
    slug, book, chapter = args
    return slug, book, chapter, get_json(f"{BASE}/c/{slug}/{book}/{chapter}.json")

def build_commentary(slug):
    jobs = [(slug, book, chapter) for book, count in BOOKS for chapter in range(1, count + 1)]
    packed = {book: {} for book, _ in BOOKS}
    print(f"Fetching {slug}: {len(jobs)} chapters…", flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
        futures = [pool.submit(fetch_commentary_chapter, job) for job in jobs]
        done = 0
        for future in concurrent.futures.as_completed(futures):
            _, book, chapter, data = future.result()
            if data and data.get("chapter"):
                packed[book][str(chapter)] = data
            done += 1
            if done % 100 == 0:
                print(f"{slug}: {done}/{len(jobs)} chapters checked", flush=True)
    count = 0
    for book, chapters in packed.items():
        if chapters:
            write_pack(ROOT / "commentaries" / slug / f"{book}.json.gz", chapters)
            count += len(chapters)
    print(f"{slug}: {count} commentary chapters packaged.", flush=True)

import re

class CCELBlockParser(__import__("html.parser", fromlist=["HTMLParser"]).HTMLParser):
    """Extract readable heading and paragraph blocks from CCEL chapter pages."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks = []
        self.tag = None
        self.parts = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "nav", "header", "footer"):
            self.skip += 1
        if not self.skip and tag in ("h1", "h2", "h3", "h4", "p", "blockquote"):
            if self.tag:
                self._finish()
            self.tag = tag
            self.parts = []

    def handle_endtag(self, tag):
        if tag in ("script", "style", "nav", "header", "footer") and self.skip:
            self.skip -= 1
        if self.tag == tag:
            self._finish()

    def handle_data(self, data):
        if self.tag and not self.skip:
            value = " ".join(data.split())
            if value:
                self.parts.append(value)

    def _finish(self):
        value = " ".join(self.parts).strip()
        if value:
            self.blocks.append((self.tag, value))
        self.tag = None
        self.parts = []

def fetch_text(url):
    req = urllib.request.Request(url, headers={"User-Agent":"DailyWord365-offline-library-builder/1.0"})
    with urllib.request.urlopen(req, timeout=45) as response:
        return response.read().decode("utf-8", errors="replace")

def build_ccel_song_of_solomon():
    """Restore the full, unabridged Matthew Henry Song of Solomon (8 chapters)."""
    # CCEL volume III: Song.ii through Song.ix are chapters 1 through 8.
    chapter_pages = ["ii", "iii", "iv", "v", "vi", "vii", "viii", "ix"]
    packed = {}
    for chapter, suffix in enumerate(chapter_pages, 1):
        url = f"https://ccel.org/ccel/henry/mhc3/mhc3.Song.{suffix}.html"
        parser = CCELBlockParser()
        parser.feed(fetch_text(url))
        blocks = parser.blocks
        entries = []
        current = None
        introduction = []
        pending_heading = []
        for tag, value in blocks:
            # CCEL renders Scripture text as paragraphs beginning with its verse number.
            match = re.match(r"^(\\d{1,2})\\s+(.+)$", value)
            if tag == "p" and match and 1 <= int(match.group(1)) <= 31:
                if current:
                    current["content"] = " ".join(current["_parts"]).strip()
                    current.pop("_parts", None)
                    entries.append(current)
                current = {
                    "type": "verse",
                    "number": int(match.group(1)),
                    "_parts": pending_heading + [value]
                }
                pending_heading = []
            elif current:
                if tag.startswith("h"):
                    pending_heading.append(value)
                else:
                    current["_parts"].append(value)
            elif tag == "p" and value:
                introduction.append(value)
            elif tag.startswith("h") and value:
                pending_heading.append(value)
        if current:
            current["content"] = " ".join(current["_parts"]).strip()
            current.pop("_parts", None)
            entries.append(current)
        # A complete source page must contain multiple verse-anchored paragraphs.
        if len(entries) < 2:
            raise RuntimeError(f"CCEL Song of Solomon chapter {chapter} could not be parsed reliably")
        packed[str(chapter)] = {
            "chapter": {
                "introduction": " ".join(introduction).strip(),
                "content": entries
            },
            "source": "CCEL, Matthew Henry's Commentary on the Whole Bible, Volume III (unabridged)",
            "sourceUrl": url
        }
        print(f"Matthew Henry Song of Solomon {chapter}: {len(entries)} anchored sections.", flush=True)
    write_pack(ROOT / "commentaries" / "matthew-henry" / "SNG.json.gz", packed)
    print("Matthew Henry: restored all 8 Song of Solomon chapters from CCEL.", flush=True)


def main():
    structure = build_structure()
    build_bible("KJV", structure)
    build_bible("BSB", structure)
    build_commentary("john-gill")
    build_commentary("matthew-henry")
    build_ccel_song_of_solomon()
    manifest = {
        "schemaVersion": 1,
        "generatedFrom": "Free Use Bible API (HelloAO) and Bolls Life",
        "bibles": ["KJV", "BSB"],
        "commentaries": ["john-gill", "matthew-henry"],
        "books": [{"id": b, "chapters": c} for b, c in BOOKS],
        "assets": [str(path.relative_to(ROOT)).replace("\\\\", "/") for path in sorted(ROOT.rglob("*.json.gz"))],
        "notes": [
            "KJV: public domain; text supplied by Bolls Life.",
            "BSB: public domain (CC0); Berean Standard Bible.",
            "John Gill and Matthew Henry: public-domain commentary texts.",
            "Commentary API source: https://bible.helloao.org/ ; API terms: https://bible.helloao.org/docs/terms.html"
        ]
    }
    ROOT.mkdir(parents=True, exist_ok=True)
    (ROOT / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print("Offline library build completed.", flush=True)

if __name__ == "__main__":
    main()
