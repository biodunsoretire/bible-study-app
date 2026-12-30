#!/usr/bin/env python3
"""Static checks for the PWA's third-party Bible-text distribution boundaries."""
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess
import sys


class InlineScripts(HTMLParser):
    def __init__(self):
        super().__init__()
        self.scripts = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        if tag.lower() != "script":
            return
        attributes = dict(attrs)
        if attributes.get("src"):
            self.current = None
            return
        script_type = (attributes.get("type") or "").lower()
        if script_type in {"application/json", "application/ld+json", "importmap"}:
            self.current = None
            return
        self.current = []

    def handle_data(self, data):
        if self.current is not None:
            self.current.append(data)

    def handle_endtag(self, tag):
        if tag.lower() == "script" and self.current is not None:
            self.scripts.append("".join(self.current))
            self.current = None


def require(condition, message):
    if not condition:
        raise SystemExit("FAIL: " + message)


def main():
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "index.html")
    html = path.read_text(encoding="utf-8")

    # Restricted YOR must not be selectable, compared, or offered for offline
    # download. OYCB is a separate licensed Yoruba edition.
    require('value="YOR"' not in html and "value='YOR'" not in html,
            "YOR remains in a translation selector")
    require('data-resource-id="YOR"' not in html,
            "YOR remains in the offline resource panel")
    require("downloadFullYorubaOffline" not in html,
            "YOR full-Bible download function remains")
    require('["YOR",' not in html,
            "YOR remains in a comparison/translation list")
    require('["OYCB", "Open Yoruba Bible"]' in html,
            "the licensed OYCB edition was unexpectedly removed")
    require('data-resource-id="OYCB"' in html,
            "OYCB is missing from offline resources")
    require('if (id === "OYCB") return countPrefix("ch_v10_OYCB_") >= 1189;' in html,
            "OYCB offline completeness check is missing")
    require(r'if (packId === "OYCB" && /^ch_v\d+_OYCB_/.test(key))' in html,
            "OYCB offline search key support is missing")
    require('if (ver === "YOR")' in html,
            "the direct-fetch guard for YOR is missing")
    require('indexedDB.open("DailyWordOfflineDB", 4)' in html,
            "the cache cleanup database migration is missing")
    require("cursor.delete()" in html,
            "restricted cached chapter deletion is missing")
    require(r"/^ch_(?:v\d+_)?YOR_/" in html,
            "restricted cache key matcher is missing")

    require('ISBE is temporarily unavailable pending verification' in html,
            "unverified ISBE retrieval is not blocked")
    require('indexedDB.open("DailyWordOfflineDB", 4)' in html,
            "ISBE cache invalidation migration is missing")
    require('delete("isbe_articles_1915")' in html,
            "previously cached ISBE article data is not removed")
    sw = Path("sw.js").read_text(encoding="utf-8")
    require('./isbe.json.gz' not in sw and './isbe-headings.json' not in sw,
            "unverified ISBE files remain in the service-worker precache")
    require('daily-word-365-v74' in sw,
            "service-worker cache version was not incremented")
    for notice_path in ("./LICENSE", "./COPYRIGHT.md", "./TRADEMARKS.md",
                        "./dictionaries/README.md", "./dictionaries/WEBSTER-1828-LICENSE.txt"):
        require(notice_path in sw, "service worker does not cache " + notice_path)
    require(not Path("isbe.json.gz").exists() and not Path("isbe-headings.json").exists(),
            "unverified ISBE source assets remain in the branch")

    # The committed resource notice must cover every pack listed by the
    # generated offline manifest and explicitly retain the two commentary IDs.
    manifest = json.loads(Path("offline-library/manifest.json").read_text(encoding="utf-8"))
    commentary_lock = json.loads(Path("offline-library/commentary-source-lock.json").read_text(encoding="utf-8"))
    require(commentary_lock.get("schemaVersion") == 1, "commentary source lock schema is missing or unsupported")
    require(commentary_lock.get("requiredLicenseUrl") == "https://creativecommons.org/publicdomain/mark/1.0/",
            "commentary source lock must require Public Domain Mark 1.0")
    require(set(commentary_lock.get("commentaries", {})) == {"john-gill", "matthew-henry"},
            "commentary source lock must pin John Gill and Matthew Henry only")
    for slug, item in commentary_lock["commentaries"].items():
        require(bool(item.get("expectedApiSha256")) and bool(item.get("packagedDirectoryTreeSha")),
                f"commentary source lock is missing a pinned hash for {slug}")
        require(item.get("verifiedLicenseUrl") == commentary_lock["requiredLicenseUrl"],
                f"commentary source lock licence mismatch for {slug}")
    notice_path = Path("offline-library/RESOURCE-NOTICES.md")
    require(notice_path.exists(), "offline resource notices are missing")
    notices = notice_path.read_text(encoding="utf-8")
    for resource_id in manifest.get("bibles", []):
        require(f"| {resource_id} |" in notices,
                f"offline resource notice is missing manifest translation {resource_id}")
    for resource_id in manifest.get("commentaries", []):
        require(resource_id in notices,
                f"offline resource notice is missing commentary {resource_id}")
    if "OYCB" in manifest.get("bibles", []):
        require("© 2009, 2017 Biblica, Inc." in notices,
                "OYCB Biblica copyright attribution is missing")
        require("CC BY-SA 4.0" in notices and "Biblica does not endorse Daily Word 365" in notices,
                "OYCB ShareAlike or non-endorsement notice is missing")
    assets = manifest.get("assets", [])
    require(not any("/YOR/" in asset or asset.startswith("YOR/") for asset in assets),
            "restricted YOR remains in the generated offline manifest")
    require(not any("isbe" in asset.lower() for asset in assets),
            "unverified ISBE remains in the generated offline manifest")
    require("commentaries/matthew-henry/SNG.json.gz" not in assets,
            "CCEL-derived Matthew Henry Song of Solomon pack remains in the manifest")

    parser = InlineScripts()
    parser.feed(html)
    require(parser.scripts, "no inline JavaScript blocks were found")
    for index, source in enumerate(parser.scripts, start=1):
        result = subprocess.run(
            ["node", "--check", "-"],
            input=source,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        if result.returncode:
            sys.stderr.write(
                f"Inline script {index} failed Node syntax validation:\n"
            )
            sys.stderr.write(result.stderr)
            raise SystemExit(result.returncode)

    print(
        f"PASS: licensing boundaries and {len(parser.scripts)} inline JavaScript blocks validated."
    )


if __name__ == "__main__":
    main()
