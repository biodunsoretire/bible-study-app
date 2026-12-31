# Commentary source and rights notice

**Status: source and rights register; not a clearance certificate.**

The PWA repository contains offline commentary packs for John Gill and Matthew Henry. Commentary rights must be assessed separately from Bible translation permissions and from the GPL licence for the original application software.

## John Gill and Matthew Henry source records

The prior Hybrid source audit records a Free Use Bible API / HelloAO catalogue verification for John Gill and Matthew Henry under the Creative Commons Public Domain Mark 1.0. That verification was tied to a specific source snapshot and exact pack hashes; it must not be treated as a blanket licence for every later file or derivative edition.

The catalogue later returned anomalous `textDirection=rtl` metadata for English commentary. The Matthew Henry API content hash also changed from the previously verified value. The Hybrid build therefore pins the previously verified PWA source revision and checks its exact selected pack hashes and archive integrity rather than silently rebuilding from changed catalogue data.

The current PWA `main` branch has diverged from the source revision pinned by the Hybrid build. Before transferring or redistributing any changed commentary files, compare the exact files against the recorded source lock and retain the source snapshot and hashes.

## Matthew Henry — Song of Solomon

The public PWA `main` branch still contains a Matthew Henry `SNG.json.gz` file until this draft is merged. This proposal removes that separate CCEL-derived digital edition from the PWA asset inventory and blocks both bundled and online fallback loading for Matthew Henry's Song of Solomon chapter. It also removes previously cached Henry SNG chapters from the local commentary store on app startup.

The remaining 65-book Matthew Henry pack is not a substitute for the held Song of Solomon edition. Do not reintroduce or replace the SNG file unless its exact source, edition and redistribution rights are independently established or written permission is obtained.

## Required handling

- Preserve the exact source URL, edition, catalogue snapshot, verification date and SHA-256/tree hashes for every commentary pack.
- Do not replace a previously verified pack with a changed API or CCEL edition without review.
- Keep Matthew Henry paragraph boundaries and verse ranges intact when transforming the data for navigation or TTS.
- A Public Domain Mark record is evidence of a public-domain status assertion; it is not a substitute for checking the exact digital source, edition and provenance.
- Obtain Nigerian intellectual-property counsel's review before making a final territorial rights statement.

The commentary resources are not relicensed by the PWA software licence. Their own rights and source conditions remain separate.
