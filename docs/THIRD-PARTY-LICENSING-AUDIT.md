# Third-party licensing audit — PWA

**Status: in progress; not a clearance certificate.**

The detailed source register is [BIBLE_TRANSLATION_CATALOG.md](../BIBLE_TRANSLATION_CATALOG.md). It records individual editions and known restrictions. It must be refreshed against the exact files shipped by the PWA and its offline packs before each release.

## Repository inspection findings

- The inspected PWA is a static web application with no root package manifest, npm lockfile or vendored node_modules directory in the main-branch tree. Its workflows and generated offline resources still need review for copied source code and build-time dependencies.
- The PWA contains large offline Scripture packs and study-resource datasets. These are not covered by the DW365 software GPL notice merely because they are stored in the same repository.
- dictionaries/README.md identifies Smith's Bible Dictionary parsed data as CC BY 4.0; Webster 1828 as CC BY-SA 4.0; and Strong's Hebrew/Greek lexicon text as public domain, digitised by Open Scriptures. Preserve the stated attribution and ShareAlike terms, and verify that the actual bundled files match these sources.
- ISBE resources are identified by the project owner as the **public-domain edition preceding Karr's revised work**. Do not attribute the app's text to Karr's revision. Record this edition distinction in resource notices; retain a provenance check that the actual compressed text and headings correspond to that pre-Karr public-domain edition rather than a later revised transcription.
- **YOR is not cleared and remains a release blocker.** The `main` baseline exposed it in the reader comparison selector and offline download panel. The draft licensing branch now removes its selector, comparison and offline-download integration; blocks direct chapter retrieval; and upgrades IndexedDB to remove previously cached YOR chapter records. The PWA licensing-boundary CI check passed on final audited branch commit `172e842ead632ce6458ec3975f761c4e307ea27b` (workflow run `52814009394`). It validated the YOR restrictions, retained OYCB cache/search support, and parsed all inline JavaScript blocks with Node syntax checks. Cloudflare Pages also completed successfully for that commit. Do not treat the public PWA as corrected until the PR is approved, merged and the production deployment is verified. OYCB remains a separate CC BY-SA 4.0 edition.
- OYCB is identified as CC BY-SA 4.0; retain Biblica attribution and trademark notices, identify adaptations and comply with ShareAlike.
- NLT, AMP and MSG remain API.Bible/publisher governed. API access and chapter caching do not grant a blanket right to bundle full text or redistribute offline packs.
- Other CC BY and CC BY-SA editions retain their own attribution, modification notices and ShareAlike obligations.

## Commentary source correction (30 December 2026)

The offline builder previously replaced Matthew Henry's Song of Solomon chapter pack with text parsed from CCEL-hosted HTML. CCEL's published copyright policy says its digital editions may be used for personal, educational or non-profit purposes and asks users to obtain permission to republish CCEL works or use them commercially. The project's proposed GPL allows commercial redistribution, so the CCEL-derived pack was incompatible with the intended distribution model without separate written permission.

Remediation on this licensing branch:
- Removed the CCEL HTML parser and the CCEL Song of Solomon rebuild call from `scripts/build_offline_library.py`.
- Removed the existing CCEL-derived `offline-library/commentaries/matthew-henry/SNG.json.gz` pack.
- Added a fail-closed metadata check before packaging John Gill and Matthew Henry from the Free Use Bible API. The builder now requires each commentary's current catalogue record to point to the Creative Commons Public Domain Mark 1.0.
- The API's terms permit caching, modification and redistribution subject to each individual resource's own notice. The current commentary catalogue identifies John Gill and Matthew Henry with the Public Domain Mark 1.0. This is the source basis for the API-delivered text, not a claim over CCEL's separate digital edition.

Sources: [CCEL Copyright Policy](https://www.ccel.org/about/copyright.html); [Free Use Bible API Terms](https://bible.helloao.org/docs/terms.html); [API commentary catalogue](https://bible.helloao.org/api/available_commentaries.json).

This correction is limited to the licensing branch. It requires the offline-library workflow and the resulting generated manifest to complete successfully before merge consideration.

## Software dependency and asset audit

No root npm dependency manifest or lockfile was found in the inspected tree. This does not prove that all source files are free of third-party code. Review HTML script/style references, service worker imports, workflow actions, copied snippets, web fonts, icons, images, audio and generated assets; record each component's exact licence and distribution conditions.

## PWA repository and workflow inventory (30 December 2026)

A recursive Git tree inspection of `main` found 937 tracked files, including 877 files under `offline-library/`. The offline-library tree contains these resource directories: BLI, BSB, GRK, HAU, HEB, IBO, KJV, LAT, LSG, LXX, LXXEXT, OST, OYCB, WEY, john-gill and matthew-henry. There is no tracked `offline-library/bible/YOR/` directory in this tree. However, `index.html` still exposes YOR in the reader selector and an action that fetches all 1,189 chapters through the live chapter-fetch path for offline caching. This is not cleared merely because a prebuilt YOR directory is absent.

The three tracked GitHub Actions workflows are:
- `.github/workflows/build-offline-library.yml`: Python 3.12 build; uses `actions/checkout@v4` and `actions/setup-python@v5`; writes generated offline-library changes back to the selected branch.
- `.github/workflows/kjv-text-audit.yml`: Python 3.12 KJV audit; uses the same floating action version tags and can commit audit changes.
- `.github/workflows/oycb-rebuild.yml`: Python 3.12 OYCB rebuild; uses the same floating action version tags and uploads rebuilt packs.

These workflow actions are third-party build dependencies. Their upstream licences, exact resolved commit SHAs and permitted use must be recorded. Version tags such as `@v4` and `@v5` are not immutable pins. The repository has no root package manifest or npm lockfile; review Python scripts for imported third-party modules and verify whether the workflow runner's standard-library-only environment is sufficient. Review the 877 offline-library files by resource directory, including commentary data and generated pack provenance, not just the Bible translation catalogue.

## Required release evidence

For every distributed resource, record: exact title/edition, author/publisher, source URL and pinned revision, copyright notice, licence identifier and version, territory/term basis where relevant, permitted use, modifications, attribution text, packaged path, checksum and approval status.

Do not mark this audit complete until:
1. Every distributed file is mapped to original DW365 authorship or a specific third-party licence.
2. All permissions cover the actual distribution and transformation method.
3. API caches and restricted resources comply with publisher agreements.
4. Required notices are included in the PWA and downloadable resources.
5. A Nigerian IP lawyer has reviewed uncertain rights and the final arrangement.
