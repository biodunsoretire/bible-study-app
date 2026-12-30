# Daily Word 365 PWA — offline resource notices (provisional audit register)

**Status: incomplete; this file is not a rights clearance certificate.** The source repository's licensing branch currently contains 875 offline-library assets. Each exact edition and packaged file must be matched to its source copyright notice and checksum before redistribution. The software licence does not override third-party resource licences.

## Translation packs identified in `offline-library/manifest.json`

| Pack ID | Edition / source identified by current audit | Current rights status and handling |
|---|---|---|
| KJV | King James Version | The underlying historic text is generally treated as public domain. Confirm the exact source edition and that no protected editorial apparatus is included. |
| BSB | Berean Standard Bible | The current catalogue records a public-domain dedication for the text. Preserve any source attribution/edition information and verify the exact pack against the source. |
| WEY | Weymouth New Testament in Modern Speech (1903) | Public-domain status is identified for the United States in the source research. Territorial treatment, including Nigeria, and the exact text source require counsel/source verification before redistribution. New Testament only. |
| LXX | Greek Septuagint collection based on Swete with eBible supplement | The Swete digital text/annotations are recorded as CC BY-SA 4.0; the Ecclesiastes supplement is identified as public domain. Preserve attribution, identify adaptations, and apply ShareAlike to adapted Swete material. |
| LXXEXT | Expanded Swete collection | CC BY-SA 4.0 for the digital text/annotations. Preserve attribution, identify changes, and distribute adapted material under the same licence. |
| OYCB | Open Yoruba Contemporary Bible (2017), eBible.org ID `yor` / Biblica; complete 66-book Bible, 1,189 chapters | Copyright © 2009, 2017 Biblica, Inc. The original work is available for free at www.biblica.com and open.bible. CC BY-SA 4.0. Preserve Biblica attribution and trademark notices, identify the USFM-to-JSON conversion, distribute adapted text under the same licence, and state that Biblica does not endorse Daily Word 365. This is distinct from restricted YOR. |
| IBO | Biblica Open Igbo Contemporary Bible | CC BY-SA 4.0. Preserve the source copyright, attribution and Biblica trademark notices; identify changes and comply with ShareAlike. |
| HAU | Biblica Open Hausa Contemporary Bible (2020) | CC BY-SA 4.0. Preserve source copyright, attribution and Biblica trademark notices; identify changes and comply with ShareAlike. |
| LSG | Louis Segond 1910 | Identified as public domain by the source catalogue. Verify the precise source edition and pack. |
| OST | Ostervald / La Sainte Bible | Identified as public domain by the source catalogue. Verify the precise source edition and pack. |
| HEB | Westminster Leningrad Codex, eBible edition | Identified as public domain. Use only the eBible edition; do not substitute separately licensed morphology/syntax datasets. Old Testament scope only. |
| GRK | SBL Greek New Testament | CC BY 4.0. Preserve copyright/source attribution and indicate conversion or other changes. New Testament scope only. |
| LAT | Clementine Vulgate 1598 / Glossa Ordinaria Migne 1880 source edition | Identified as public domain by the source catalogue. Verify the exact source edition and packaged text; current app scope is limited to its 66-book navigator. |
| BLI | Bíblia Livre (2018), Brazilian Portuguese, eBible.org `porbr2018` source archive; copyright © 2018 Diego Santos, Mario Sérgio and Marco Teles | CC BY 3.0 Brazil. Preserve the authors' attribution and copyright notice, retain a link to the exact source copyright page, identify the conversion/adaptation, and include the licence notice with the pack. Territorial treatment still requires counsel review before public redistribution. |

The table summarises the research register, not a substitute for the original per-edition notices. Obtain and retain the copyright/permission file distributed with each exact source archive. The eBible catalogue is not a blanket licence: each translation has its own notice.

## Commentary packs

- **john-gill — John Gill:** the offline builder validates the Free Use Bible API catalogue's Public Domain Mark 1.0 metadata and pinned SHA-256. The 30 December 2026 catalogue returned anomalous `textDirection=rtl` for English while the pinned content SHA-256 remained unchanged; the builder therefore preserves only the exact previously verified packaged tree and does not rebuild this commentary until the upstream metadata is corrected.
- **matthew-henry — Matthew Henry:** Public Domain Mark 1.0 metadata and API SHA-256 `dd7ed69db2c66469328b6b397f352ad9b8de7b693e33fd848ef2cfb57a97f967` were verified in workflow run 52819950239. The API later reported a different hash (`e381a8dd7d2c9a2bd8d1c3b444a9cde2a8dd11b11c73b0e8c149c4c477c3ad28`) and anomalous `textDirection=rtl` for English. The build therefore preserves only the exact previously verified packaged tree pinned in `offline-library/commentary-source-lock.json`; it imports no changed content until reviewed. The CCEL-derived Song of Solomon pack has been removed and is not rebuilt. Do not substitute CCEL's separate digital edition without written permission.
- The catalogue metadata and hashes are checked at build time; retain the exact API catalogue snapshot and generated hashes with each release's evidence.

## Excluded / held resources

- **YOR:** not cleared. Removed from the licensing-branch UI, download and fetch paths; prior cached YOR chapters are deleted by the IndexedDB migration. No YOR text may be redistributed pending exact-edition written permission.
- **ISBE:** held pending proof of the exact 1915 edition, source archive, transcription provenance and territorial status. Its data files and cached copies are removed/disabled on this branch.
- NLT, AMP and MSG remain subject to API.Bible and publisher agreements. API access does not grant blanket offline-pack redistribution rights.
- No third-party image, audio, font or artwork rights are granted by the Scripture-text licences. Any such bundled assets require a separate asset register and source evidence.

## Separate dictionary notices

The repository's dictionary register identifies:
- Smith's Bible Dictionary parsed dataset: CC BY 4.0; retain attribution to the dataset source project.
- Webster 1828 parsed data: CC BY-SA 4.0; retain attribution and ShareAlike for adaptations.
- Strong's Hebrew/Greek lexicon text: public-domain underlying text, digitised by Open Scriptures; preserve source/digitisation attribution.

These dictionary resources are not licensed by this offline Bible-pack notice. See `dictionaries/README.md` and verify the exact bundled files.

## Required before release

For every pack and asset, record the precise edition, author/publisher, source URL and immutable revision, original copyright notice, licence/version, territorial basis, permitted transformations, attribution, modifications, packaged paths, SHA-256 checksums and review outcome. Confirm that the generated manifest and the notice file describe the same files. Obtain Nigerian IP counsel's review of territorial and derivative-work questions.


## App identity icon provenance hold

The current repository tree contains `icon.svg`, `icon-192.png` and `icon-512.png`. Their original creation records, source files and any third-party elements have not yet been independently verified in the repository. Treat these as a separate branding/artwork provenance item: confirm they were created for Daily Word 365 by the project owner or record the actual creator and licence before making a blanket originality or ownership statement.


## External services and online reference sources (not bundled Bible packs)

- **API.Bible / FUMS:** the PWA loads the FUMS v3 script from `https://pkg.api.bible/fumsV3.min.js`, reports `meta.fumsToken` with `trackView`, and displays the API-provided copyright metadata. API.Bible terms require FUMS for web-based Scripture interfaces and hybrid apps with embedded web views. The API/Bible content is not licensed by the DW365 software licence; each version's copyright metadata and separate publisher agreement governs. The project is intended to remain ad-free, subscription-free and non-commercial. Do not bundle or sublicense API.Bible content without explicit permission. Terms: https://www.api.bible/terms-and-conditions ; FUMS guide: https://care.api.bible/article/417-understanding-fums.
- **GoatCounter:** the external `count.js` integration is ISC-licensed; the hosted analytics service is operated separately. Preserve its ISC notice if the script is ever vendored. Hosted-service terms/privacy and the app's data-collection disclosure remain separate from the software licence. Source licence: https://github.com/arp242/goatcounter/blob/main/LICENSE.
- **Free Dictionary API (dictionaryapi.dev):** used as a live external lookup while preparing the optional local core-reference cache. The API server project is GPL-3.0, but that does not license the returned dictionary text. Returned entries can carry per-entry licence/source metadata (Wiktionary-derived content, commonly CC BY-SA). The current cache record does not retain those per-entry fields, so this use requires attribution/caching review before the offline core-reference downloader is treated as cleared. Do not bundle the API's returned text into the app or a release artifact.
- **Wikisource / Easton's Bible Dictionary:** the core-reference downloader retrieves Easton's Bible Dictionary extracts through the Wikisource API. The original 1897 work is historic/public-domain material, but the exact transcription and source page should be retained with each cached extract; cite the source title and Wikisource page. No bulk text is bundled in the repository.
- **Google Calendar and WhatsApp:** the app constructs external share links only; it does not bundle their code or content.



**API.Bible terms note:** Current Terms (last updated 15 December 2026) prohibit content modification and redistribution without written approval, require per-version copyright/citation and direct third-party IP licensing where applicable, require FUMS on cached and fresh views, and require cache refresh within 30 days. Their express temporary TTS permission lists NLT and The Message (subject to current licence) but not AMP; the permitted audio is limited to one chapter at a time with no stored/downloaded audio. API.Bible also specifies DRM/copy and territorial restrictions. These matters remain a written-permission/legal-review gate.
