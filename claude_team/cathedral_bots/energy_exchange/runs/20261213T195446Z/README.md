# Reproduction and publication receipt

Candidate conditional results only; no physical gate closure or manager validation. See REPORT.md for proof, scope, provenance, failed attempts, dependencies and next tests.

```
cat replay.part00.b64 replay.part01.b64 | base64 -d > replay.zip
sha256sum replay.zip
unzip replay.zip -d replay
cd replay
sha256sum -c SHA256SUMS
```
Expected ZIP SHA256: bbc35d6fcb070f5a34c0d70866f9b4bedd69a9669b236cdbff863b3d75d44d6e. Obtain pinned NOV7 source as nov7.py from the path and hash in REPORT.md. Run the commands in its Replay section; original source excluded from archive. The ZIP also contains the exact report and raw outputs.

Readback matched submitted contents at the following commits:
- REPORT.md: 5e0d225b3055c9c3bf218fa24679f3add0315482
- replay.part00.b64: 81560eab5af23b27973117c2e7186bb800306dd6
- replay.part01.b64: 1d188a3b3be85bef86a662bf4349465fd1e190ca

Rank/support certification and leading non-RWA stress bounds are conditional on the named model and arithmetic assumptions, with independent review pending. No RH activity or schedule change.
