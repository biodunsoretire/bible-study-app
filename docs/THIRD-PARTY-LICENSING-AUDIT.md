# Third-party licensing audit — PWA

**Status: in progress; not a clearance certificate.**

The detailed source register is [BIBLE_TRANSLATION_CATALOG.md](../BIBLE_TRANSLATION_CATALOG.md). It records individual editions and known restrictions. It must be refreshed against the exact files shipped by the PWA and its offline packs before each release.

## Repository inspection findings

- The inspected PWA is a static web application with no root package manifest, npm lockfile or vendored node_modules directory in the main-branch tree. Its workflows and generated offline resources still need review for copied source code and build-time dependencies.
- The PWA contains large offline Scripture packs and study-resource datasets. These are not covered by the DW365 software GPL notice merely because they are stored in the same repository.
- dictionaries/README.md identifies Smith's Bible Dictionary parsed data as CC BY 4.0; Webster 1828 as CC BY-SA 4.0; and Strong's Hebrew/Greek lexicon text as public domain, digitised by Open Scriptures. Preserve the stated attribution and ShareAlike terms, and verify that the actual bundled files match these sources.
- **ISBE (1915) is not cleared.** The project owner's description of the intended pre-Karr public-domain edition is not yet supported by an identified source archive, edition statement, digitisation provenance or matching checksums. The licensing branch now disables ISBE lookup/download, removes the article/headword files, deletes previously cached article records on database upgrade, and excludes both files from service-worker precache. Do not restore or distribute the data until the exact edition and source are documented and the text is verified against that edition.
- **YOR is not cleared and remains a release blocker.** The `main` baseline exposed it in the reader comparison selector and offline download panel. The draft licensing branch now removes its selector, comparison and offline-download integration; blocks direct chapter retrieval; and upgrades IndexedDB to remove previously cached YOR chapter records. The PWA licensing-boundary CI check passed on commit `8e00294e410e23f4192371294044df4224590b39` (run `52818724474`). The offline-library build then passed on the same source commit (run `52818724366`): John Gill 1,189 chapters and Matthew Henry 1,166 chapters were packaged from the API after Public Domain Mark and pinned-hash validation; no CCEL-derived Song of Solomon pack was regenerated. The build also regenerated the library manifest and resource notices. Cloudflare Pages completed its branch-preview deployment after the generated files were pushed. These are branch checks only; the public PWA remains unchanged until merge and production deployment. Do not treat the public PWA as corrected until the PR is approved, merged and the production deployment is verified. OYCB remains a separate CC BY-SA 4.0 edition.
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

## Latest offline-library rebuild validation (30 December 2026)

Build runs [52849835861](https://github.com/biodunsoretire/bible-study-app/actions/runs/52849835861) and [52850295656](https://github.com/biodunsoretire/bible-study-app/actions/runs/52850295656) completed resource generation successfully, validating the KJV, BSB, OYCB, IBO, LSG, OST, BLI, HAU, HEB, GRK and LAT packs and retaining the exact previously verified John Gill and Matthew Henry trees under the metadata/hash holds above. Their first push attempts were rejected because the licensing branch advanced concurrently. The generated 745-file library update is now present on the licensing branch as GitHub Actions commit [795a951f3273686e8404718aef3e0356c1715d72](https://github.com/biodunsoretire/bible-study-app/commit/795a951f3273686e8404718aef3e0356c1715d72). The workflow now retries safe fetch/rebase/push operations and never force-pushes. The commit is on the draft PR branch only; it has not changed production main or the public site.

## Commentary coverage and source hashes

The API commentary catalogue currently identifies John Gill with 66 books and 1,189 chapters, and Matthew Henry with 65 books and 1,167 chapters. The successful offline build packaged 1,189 Gill chapters and 1,166 Henry chapters; one Henry chapter in the catalogue coverage did not return a chapter payload and is therefore not included as a text pack. The UI labels Henry as 65 books / 1,167 catalogue chapters and makes clear that not all books/chapters are available. The builder fails closed if either resource's Public Domain Mark URL or pinned catalogue SHA-256 changes.

The 30 December 2026 catalogue check also returned `textDirection: rtl` for the English John Gill resource, while its pinned catalogue SHA-256 remained unchanged. This is treated as an upstream metadata anomaly, not evidence that the verified text changed. The builder now preserves the John Gill pack only if its complete Git tree matches the independently pinned tree hash; otherwise the build fails closed. The same exact-tree hold remains in place for Matthew Henry, whose catalogue SHA-256 changed. Neither anomaly is silently accepted as a new text revision.

## ISBE source and distribution hold (30 December 2026)

The repository previously contained `isbe.json.gz` and `isbe-headings.json`, served them to the PWA, and allowed users to download/cache the article corpus. The files' source URL, original edition scan, transcription history, copyright notice and checksum-to-source verification were not established by the inspected repository records. The owner's intended pre-Karr 1915 edition identification is a useful lead, not enough evidence to certify that the current compressed data is that edition.

Remediation on this licensing branch:
- The PWA now refuses ISBE article retrieval and headword indexing.
- The IndexedDB schema upgrade deletes the old `isbe_articles_1915` cache.
- The offline-resource card is disabled and clearly states that verification is pending.
- The service worker no longer precaches either ISBE file and increments its cache version.
- Both unverified source files were removed from this licensing branch.
- The Hybrid branch likewise disables ISBE retrieval and removes its Prepare action.

This is a temporary rights hold, not a finding that the 1915 literary work itself is protected. To restore the feature, identify the precise edition and digitised source, verify the actual article text and headings against that source, document territorial copyright status and any digital-transcription rights, and add checksums and attribution.

## Software dependency and asset audit

No root npm dependency manifest or lockfile was found in the inspected tree. This does not prove that all source files are free of third-party code. Review HTML script/style references, service worker imports, workflow actions, copied snippets, web fonts, icons, images, audio and generated assets; record each component's exact licence and distribution conditions.

## PWA repository and workflow inventory (30 December 2026)

A recursive Git tree inspection of `main` found 937 tracked files, including 877 files under `offline-library/`. The offline-library tree contains these resource directories: BLI, BSB, GRK, HAU, HEB, IBO, KJV, LAT, LSG, LXX, LXXEXT, OST, OYCB, WEY, john-gill and matthew-henry. There is no tracked `offline-library/bible/YOR/` directory in this tree. However, `index.html` still exposes YOR in the reader selector and an action that fetches all 1,189 chapters through the live chapter-fetch path for offline caching. This is not cleared merely because a prebuilt YOR directory is absent.

Workflow action revisions and upstream MIT licence evidence are recorded in [WORKFLOW-DEPENDENCIES.md](WORKFLOW-DEPENDENCIES.md). The three tracked workflows use those pinned commits:
- `.github/workflows/build-offline-library.yml`: Python 3.12 build; uses `actions/checkout@v4` and `actions/setup-python@v5`; writes generated offline-library changes back to the selected branch.
- `.github/workflows/kjv-text-audit.yml`: Python 3.12 KJV audit; uses the same floating action version tags and can commit audit changes.
- `.github/workflows/oycb-rebuild.yml`: Python 3.12 OYCB rebuild; uses the same floating action version tags and uploads rebuilt packs.

These workflow actions are third-party build dependencies. Their upstream licences and pinned commit identities must still be recorded and periodically reviewed. The repository has no root package manifest or npm lockfile; review Python scripts for imported third-party modules and verify whether the workflow runner's standard-library-only environment is sufficient. Review the 877 offline-library files by resource directory, including commentary data and generated pack provenance, not just the Bible translation catalogue.

## Authorship review

The commit-history review is recorded in [AUTHORSHIP-REVIEW.md](AUTHORSHIP-REVIEW.md). Git history identifies the repository account authors but does not prove sole authorship, assignments or rights in copied material. Owner confirmation and any necessary contributor grants remain required.

## Required release evidence

For every distributed resource, record: exact title/edition, author/publisher, source URL and pinned revision, copyright notice, licence identifier and version, territory/term basis where relevant, permitted use, modifications, attribution text, packaged path, checksum and approval status.

Do not mark this audit complete until:
1. Every distributed file is mapped to original DW365 authorship or a specific third-party licence.
2. All permissions cover the actual distribution and transformation method.
3. API caches and restricted resources comply with publisher agreements.
4. Required notices are included in the PWA and downloadable resources.
5. A Nigerian IP lawyer has reviewed uncertain rights and the final arrangement.


## Commentary hash-change hold (30 December 2026)

A later rebuild attempt, [workflow run 52847594027](https://github.com/biodunsoretire/bible-study-app/actions/runs/52847594027), stopped at the fail-closed Matthew Henry metadata check. The runner received catalogue hash `e381a8dd7d2c9a2bd8d1c3b444a9cde2a8dd11b11c73b0e8c149c4c477c3ad28`, while the previously reviewed/pinned hash is `dd7ed69db2c66469328b6b397f352ad9b8de7b693e33fd848ef2cfb57a97f967`. The API metadata still identified the resource with the Public Domain Mark URL at the point the check ran, but the content identity changed. No new commentary pack was committed by that failed run. Do not update the expected hash or package the changed content until the upstream source revision and content difference have been reviewed. The John Gill hash remained unchanged. A fresh build is being attempted after recording this hold; if the mismatch persists, keep the commentary build blocked.


## BLI source identification correction (30 December 2026)

The PWA builder's BLI source is now identified as eBible.org's `porbr2018` archive. The exact copyright page identifies the work as the Brazilian Portuguese Bible updated from João Ferreira de Almeida's 1819 Textus Receptus edition, copyright © 2018 Diego Santos, Mario Sérgio and Marco Teles, under CC BY 3.0 Brazil, with reproduction permitted when source and authors are mentioned. Source: https://ebible.org/porbr2018/copyright.htm. This corrects the earlier provisional hold in the resource notice. Preserve all three author names and the source URL, and have counsel confirm the Brazilian licence's application to Nigerian distribution and the converted pack.


## External service and reference-content audit (30 December 2026)

The PWA's external integrations were inspected in `index.html`. API.Bible's FUMS v3 script is loaded externally and the code reports the returned `fumsToken` using `trackView`; the Scripture parser also receives the API copyright field. API.Bible's current terms require FUMS for web-based and embedded hybrid Scripture interfaces, prohibit sublicensing API content, and require per-version copyright/rights review. This is not a blanket grant for NLT, AMP, MSG or any other translation. The product's ad-free, subscription-free model must remain consistent with the non-commercial agreement. Sources: https://www.api.bible/terms-and-conditions and https://care.api.bible/article/417-understanding-fums.

GoatCounter's `count.js` is externally loaded; its integration script is ISC-licensed, while the hosted analytics service is governed separately. Source licence: https://github.com/arp242/goatcounter/blob/main/LICENSE.

The optional core-reference cache uses Wikisource Easton's Bible Dictionary extracts and dictionaryapi.dev entries. The latter's server code being GPL-3.0 does not license the API's returned data; per-entry attribution/licence metadata can be supplied with the response but is not currently retained in the cached record. This is an outstanding attribution/cache compliance item. Do not add the returned definitions to any bundled release. Retain source-page attribution for Easton's extracts.


### API.Bible compliance conditions requiring written confirmation

The current API.Bible Terms and Conditions were updated 15 December 2026. They impose several conditions beyond the non-commercial/no-ads rule:
- Section 4 prohibits altering or modifying the structure/content of API content and prohibits sublicensing/distribution without written approval.
- Third-party IP content may require a direct end-user licence with the relevant IP Holder; API access alone is not a blanket licence for each translation.
- Section 7 requires translation-specific copyright and source citations in context and a linked copyright page.
- Section 9.10's express ephemeral in-app TTS permission lists Good News Translation and CEV from American Bible Society, plus NLT and The Message from Tyndale. AMP is not listed. NLT/MSG TTS is limited to one chapter at a time, no recording/storage of the resulting audio, and no download/distribution outside the app.
- Section 11 requires offline-cached API content to be checked and updated at least every 30 days and to be no more than 30 days out of date.
- Section 12 requires security/DRM measures that restrict copying/distribution, printing beyond 100 verses, territory and device use. The DW365 verse-copy feature and lack of dedicated API-content DRM require written clarification or remediation.
- FUMS is required for web and hybrid WebView apps; the JavaScript tracker must receive a view event each time content is displayed, including from cache.

The PWA currently loads the FUMS v3 script, stores the FUMS token with each cached chapter, reports it for fresh and cached chapter views, and uses 14-day freshness / 30-day maximum cache age. The Hybrid WebView now loads and initializes the FUMS queue and persists/reports the token for fresh and cached chapter views; its cache uses 14-day freshness / 30-day maximum age. Both code paths still parse API content into the app's verse structure and provide user copy controls. Obtain written API.Bible/IP Holder confirmation that this transformation, cache, copy behavior, territory and any audio workflow are permitted under the current application agreement before merging. The app's no-ad/no-subscription/no-paid-feature model matches the published non-commercial agreement, but that alone does not clear the content.
