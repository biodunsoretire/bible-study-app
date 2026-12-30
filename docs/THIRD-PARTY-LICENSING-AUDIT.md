# Third-party licensing audit — PWA

**Status: in progress; not a clearance certificate.**

The detailed source register is [BIBLE_TRANSLATION_CATALOG.md](../BIBLE_TRANSLATION_CATALOG.md). It records individual editions and known restrictions. It must be refreshed against the exact files shipped by the PWA and its offline packs before each release.

## Repository inspection findings

- The inspected PWA is a static web application with no root package manifest, npm lockfile or vendored node_modules directory in the main-branch tree. Its workflows and generated offline resources still need review for copied source code and build-time dependencies.
- The PWA contains large offline Scripture packs and study-resource datasets. These are not covered by the DW365 software GPL notice merely because they are stored in the same repository.
- dictionaries/README.md identifies Smith's Bible Dictionary parsed data as CC BY 4.0; Webster 1828 as CC BY-SA 4.0; and Strong's Hebrew/Greek lexicon text as public domain, digitised by Open Scriptures. Preserve the stated attribution and ShareAlike terms, and verify that the actual bundled files match these sources.
- isbe.json.gz and isbe-headings.json are present, but the inspected repository documentation did not establish their source edition, transcription source or redistribution licence. Treat ISBE assets as **unverified** until provenance and rights are documented.
- The existing YOR Bíbélì Mímọ́ edition remains separately unresolved in the translation catalogue. Do not infer permission from OYCB.
- OYCB is identified as CC BY-SA 4.0; retain Biblica attribution and trademark notices, identify adaptations and comply with ShareAlike.
- NLT, AMP and MSG remain API.Bible/publisher governed. API access and chapter caching do not grant a blanket right to bundle full text or redistribute offline packs.
- Other CC BY and CC BY-SA editions retain their own attribution, modification notices and ShareAlike obligations.

## Software dependency and asset audit

No root npm dependency manifest or lockfile was found in the inspected tree. This does not prove that all source files are free of third-party code. Review HTML script/style references, service worker imports, workflow actions, copied snippets, web fonts, icons, images, audio and generated assets; record each component's exact licence and distribution conditions.

## Required release evidence

For every distributed resource, record: exact title/edition, author/publisher, source URL and pinned revision, copyright notice, licence identifier and version, territory/term basis where relevant, permitted use, modifications, attribution text, packaged path, checksum and approval status.

Do not mark this audit complete until:
1. Every distributed file is mapped to original DW365 authorship or a specific third-party licence.
2. All permissions cover the actual distribution and transformation method.
3. API caches and restricted resources comply with publisher agreements.
4. Required notices are included in the PWA and downloadable resources.
5. A Nigerian IP lawyer has reviewed uncertain rights and the final arrangement.
