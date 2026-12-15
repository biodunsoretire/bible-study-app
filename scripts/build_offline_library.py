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

def build_bible(translation):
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
        payload = grouped.get(str(dict((b, i + 1) for i, (b, _) in enumerate(BOOKS)).get(book)), None)
        # Bolls book numbers follow the standard 1–66 canonical order.
        book_number = next(i + 1 for i, item in enumerate(BOOKS) if item[0] == book)
        payload = grouped.get(str(book_number), {})
        if payload:
            write_pack(ROOT / "bible" / translation / f"{book}.json.gz", payload)
    print(f"{translation}: {len(rows):,} verses packaged.", flush=True)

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

def main():
    build_bible("KJV")
    build_bible("BSB")
    build_commentary("john-gill")
    build_commentary("matthew-henry")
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
