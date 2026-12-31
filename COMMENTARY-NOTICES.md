# Commentary source and rights notice

**Status: source and rights register; not a clearance certificate.**

The PWA repository contains offline commentary packs for John Gill and Matthew Henry. Commentary rights must be assessed separately from Bible translation permissions and from the GPL licence for the original application software.

## John Gill and Matthew Henry source records

The prior Hybrid source audit records a Free Use Bible API / HelloAO catalogue verification for John Gill and Matthew Henry under the Creative Commons Public Domain Mark 1.0. That verification was tied to a specific source snapshot and exact pack hashes; it must not be treated as a blanket licence for every later file or derivative edition.

The catalogue later returned anomalous `textDirection=rtl` metadata for English commentary. The Matthew Henry API content hash also changed from the previously verified value. The Hybrid build therefore pins the previously verified PWA source revision and checks its exact selected pack hashes and archive integrity rather than silently rebuilding from changed catalogue data.

The current PWA `main` branch has diverged from the source revision pinned by the Hybrid build. Before transferring or redistributing any changed commentary files, compare the exact files against the recorded source lock and retain the source snapshot and hashes.

## Matthew Henry — Song of Solomon

The current PWA repository contains a Matthew Henry `SNG.json.gz` file. The Hybrid rights review identifies the Song of Solomon pack as a separate CCEL-derived digital edition and excludes it from the Hybrid distributable pack.

Do not assume that the HelloAO Public Domain Mark record for the previously verified Matthew Henry pack clears this separate CCEL-derived file. Do not redistribute or transfer this file into another edition unless its exact source, edition and redistribution rights are independently established or written permission is obtained. The Hybrid pack excludes it; this notice records that the PWA source still requires a separate decision.

## Required handling

- Preserve the exact source URL, edition, catalogue snapshot, verification date and SHA-256/tree hashes for every commentary pack.
- Do not replace a previously verified pack with a changed API or CCEL edition without review.
- Keep Matthew Henry paragraph boundaries and verse ranges intact when transforming the data for navigation or TTS.
- A Public Domain Mark record is evidence of a public-domain status assertion; it is not a substitute for checking the exact digital source, edition and provenance.
- Obtain Nigerian intellectual-property counsel's review before making a final territorial rights statement.

The commentary resources are not relicensed by the PWA software licence. Their own rights and source conditions remain separate.
