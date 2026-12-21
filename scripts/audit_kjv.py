#!/usr/bin/env python3
"""Compare the app's complete KJV corpus and KJV Lite cleaning path with eBible's 1769 KJV."""
from __future__ import annotations
import collections, difflib, gzip, html, json, pathlib, re, sys, unicodedata, urllib.request, zipfile, io

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_offline_library import BOOKS, parse_oycb_usfm

REFERENCE_URL = "https://ebible.org/Scriptures/eng-kjv2006_usfm.zip"
PACK_DIR = ROOT / "offline-library" / "bible" / "KJV"
OUT_DIR = ROOT / "audit-output"
BOOK_NAMES = [
"Genesis","Exodus","Leviticus","Numbers","Deuteronomy","Joshua","Judges","Ruth",
"1 Samuel","2 Samuel","1 Kings","2 Kings","1 Chronicles","2 Chronicles","Ezra","Nehemiah",
"Esther","Job","Psalms","Proverbs","Ecclesiastes","Song of Solomon","Isaiah","Jeremiah",
"Lamentations","Ezekiel","Daniel","Hosea","Joel","Amos","Obadiah","Jonah","Micah","Nahum",
"Habakkuk","Zephaniah","Haggai","Zechariah","Malachi","Matthew","Mark","Luke","John","Acts",
"Romans","1 Corinthians","2 Corinthians","Galatians","Ephesians","Philippians","Colossians",
"1 Thessalonians","2 Thessalonians","1 Timothy","2 Timothy","Titus","Philemon","Hebrews",
"James","1 Peter","2 Peter","1 John","2 John","3 John","Jude","Revelation"
]

def decode_markup(value):
    text = str(value or "")
    for _ in range(3):
        decoded = html.unescape(text)
        if decoded == text: break
        text = decoded
    # Strip USFM added-word wrappers while retaining the enclosed word.
    text = re.sub(r"\\\+?w\*?", " ", text, flags=re.I)
    text = re.sub(r"<S\b[^>]*>[\s\S]*?</S>", " ", text, flags=re.I)
    text = re.sub(r"\[\[STRONG:[HG]\d+\]\]", " ", text, flags=re.I)
    text = re.sub(r"<[^>]*>", " ", text)
    text = text.replace("¶", " ")
    return re.sub(r"\s+", " ", html.unescape(text)).strip()
def app_footnote_cleaner(value):
    source = str(value or "")
    source = re.sub(r"<(?:RF|FI|FR|FO)\b[^>]*>([\s\S]*?)</(?:RF|FI|FR|FO)>", " ", source, flags=re.I)
    source = re.sub(r"([.!?])\s+([^.!?]*?:\s*(?:Heb\.|Or\b|Chald\.|Gr\.)[\s\S]*)$", lambda m:m.group(1), source, flags=re.I)
    return decode_markup(source)

def words(value):
    value = unicodedata.normalize("NFKC", value).casefold()
    return re.findall(r"[a-z]+(?:['’][a-z]+)?|\d+", value)

def load_reference():
    request = urllib.request.Request(REFERENCE_URL, headers={"User-Agent":"DailyWord365-KJV-audit/1.0"})
    with urllib.request.urlopen(request, timeout=120) as response:
        archive_bytes = response.read()
    reference = {}
    with zipfile.ZipFile(io.BytesIO(archive_bytes)) as archive:
        for name in archive.namelist():
            if not name.lower().endswith((".usfm", ".sfm")): continue
            source = archive.read(name).decode("utf-8-sig", errors="replace")
            book, chapters, _ = parse_oycb_usfm(source, "eBible 1769 KJV reference")
            if book and chapters:
                reference[book] = {
                    chapter:{int(row["verse"]):str(row["text"]) for row in rows}
                    for chapter, rows in chapters.items()
                }
    return reference

def main():
    OUT_DIR.mkdir(exist_ok=True)
    reference = load_reference()
    if len(reference) != 66:
        raise RuntimeError(f"Reference archive parsed {len(reference)} books; expected 66.")
    mismatches, missing_app, missing_reference, leftover_strong = [], [], [], []
    totals = collections.Counter()
    for index, (book_code, _) in enumerate(BOOKS):
        book_name = BOOK_NAMES[index]
        pack_path = PACK_DIR / f"{book_code}.json.gz"
        if not pack_path.exists():
            missing_app.append(book_code); continue
        with gzip.open(pack_path, "rt", encoding="utf-8") as handle:
            app_pack = json.load(handle)
        ref_pack = reference.get(book_code, {})
        for chapter, ref_rows in ref_pack.items():
            app_rows = app_pack.get(str(chapter))
            if not isinstance(app_rows, list):
                missing_app.append(f"{book_code} {chapter}"); continue
            app_by_verse = {int(row["verse"]):str(row.get("text", "")) for row in app_rows}
            for verse, ref_text in ref_rows.items():
                ref_text = decode_markup(ref_text)
                raw_app = app_by_verse.get(verse)
                if raw_app is None:
                    missing_app.append(f"{book_code} {chapter}:{verse}"); continue
                if re.search(r"<S\b|\[\[STRONG:", raw_app, flags=re.I):
                    leftover_strong.append(f"{book_code} {chapter}:{verse}")
                cleaned = app_footnote_cleaner(raw_app)
                if re.search(r"<S\\b|\\[\\[STRONG:", cleaned, flags=re.I):
                    leftover_strong.append(f"{book_code} {chapter}:{verse}")
                ref_tokens, app_tokens = words(ref_text), words(cleaned)
                totals["reference_verses"] += 1
                totals["app_verses"] += 1
                for label in ("KJV", "KJV Lite"):
                    if app_tokens != ref_tokens:
                        totals[label + "_mismatches"] += 1
                        changes = []
                        for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(a=ref_tokens,b=app_tokens).get_opcodes():
                            if tag != "equal":
                                changes.append({"kind":tag,"reference":" ".join(ref_tokens[i1:i2]),"app":" ".join(app_tokens[j1:j2])})
                        mismatches.append({"translation":label,"reference":f"{book_name} {chapter}:{verse}",
                            "reference_text":ref_text,"app_text":cleaned,"word_differences":changes})
            for verse in sorted(set(app_by_verse)-set(ref_rows)):
                missing_reference.append(f"{book_code} {chapter}:{verse}")
    report = {"reference":REFERENCE_URL,
      "referenceEdition":"eBible.org King James (Authorized) Version, standardized 1769 text, public domain",
      "books_parsed":len(reference),"totals":dict(totals),
      "missing_app_verses_or_chapters":missing_app,"app_verses_without_reference":missing_reference,
      "strong_markup_left_in_source_text":leftover_strong,"mismatches":mismatches}
    (OUT_DIR/"kjv-audit.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    lines = ["# Daily Word 365 KJV / KJV Lite full-text audit","",f"Reference: {REFERENCE_URL}",
      "Edition: eBible.org KJV, standardized 1769 text (public domain).","",
      f"- Reference verses compared: {totals['reference_verses']}",
      f"- KJV word-level mismatches: {totals['KJV_mismatches']}",
      f"- KJV Lite word-level mismatches: {totals['KJV Lite_mismatches']}",
      f"- Missing app verses/chapters: {len(missing_app)}",
      f"- App-only verses: {len(missing_reference)}",
      f"- Strong markup in source verse text: {len(leftover_strong)}","",
      "No text is automatically changed by this audit. Every discrepancy is reported for review.","","## Discrepancies",""]
    for item in mismatches:
        lines += [f"### {item['translation']} — {item['reference']}",
          f"- Reference: {item['reference_text']}",f"- App: {item['app_text']}",
          f"- Word differences: {json.dumps(item['word_differences'],ensure_ascii=False)}",""]
    (OUT_DIR/"kjv-audit.md").write_text("\n".join(lines),encoding="utf-8")
    print("\n".join(lines[:20]))
    print(f"Full discrepancy report: {OUT_DIR/'kjv-audit.md'}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
