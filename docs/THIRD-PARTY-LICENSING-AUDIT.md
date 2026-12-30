# Third-party licensing audit — PWA

**Status: in progress; not a clearance certificate.**

The detailed source register is [BIBLE_TRANSLATION_CATALOG.md](../BIBLE_TRANSLATION_CATALOG.md). It records individual editions and known restrictions. It must be refreshed against the exact files shipped by the PWA and its offline packs before each release.

## Known content boundaries

- KJV and other identified public-domain editions: retain exact edition/source evidence; do not assume all translations or apparatus are public domain.
- OYCB: CC BY-SA 4.0; preserve Biblica attribution and trademark notices, identify adaptations and comply with ShareAlike.
- NLT, AMP and MSG: API.Bible/publisher governed. API access and chapter caching do not grant a blanket right to bundle full text or redistribute offline packs.
- Existing YOR Bíbélì: source and redistribution rights remain separately unresolved in the catalogue; do not infer permission from OYCB.
- Other CC BY and CC BY-SA editions: keep resources separately identifiable and preserve attribution, modification notices and ShareAlike obligations.
- Dictionaries, commentaries, Strong's/lexicon data, fonts, icons, audio, images, media and third-party scripts/libraries require separate provenance and licence evidence.

## Software dependency and asset audit

A complete audit of embedded JavaScript libraries, copied vendor code, web fonts, images, audio, build tooling and generated assets has not yet been completed. Review source files, lockfiles where present, vendor bundles and resource directories; record each component's exact licence and distribution conditions.

## Required release evidence

For every distributed resource, record: exact title/edition, author/publisher, source URL and pinned revision, copyright notice, licence identifier and version, territory/term basis where relevant, permitted use, modifications, attribution text, packaged path, checksum and approval status.

Do not mark this audit complete until:
1. Every distributed file is mapped to original DW365 authorship or a specific third-party licence.
2. All permissions cover the actual distribution and transformation method.
3. API caches and restricted resources comply with publisher agreements.
4. Required notices are included in the PWA and downloadable resources.
5. A Nigerian IP lawyer has reviewed uncertain rights and the final arrangement.
