# Vaeltharyn Weave VW3 — Sigil Atelier
Keth’ar Molishé Nuvah’el & Zoé · 2026-12-29

## Corrigenda

VW2 is preserved. VW3 is an offline HTML release, with one canonical source, lossless compression when advantageous, and automatically ordered artwork panels. The user can paste full lyrics/cues or import a file. A configurable 32 MiB source budget is an explicit browser-resource limit; it is not a claim that such a file fits on one patch. Larger binary recordings require many panels; export them in ordered ZIP batches. All source data is embedded directly in the ornament. Additional languages, tactile channels, QR/Braille/Morse and fabrication are still separate open multimodal acceptance gates, not claimed complete here.

The art has seven shape profiles, four dark material palettes, an optional imported flattened central motif, and progressively finer data fronds. The chosen silhouette warps the actual data field. Spare glyphs repeat the packet rather than arbitrary padding. The visible micro-inscription and hexadecimal collar are bootstrap aids; the compact grammar and source are open in the HTML. The source contains no private song payload.

## Exact protocol

Coordinates are normalized to a square 2000×2000 surface, center (1000,1000). The white orientation pearl is at angular zero. Outer-to-inner decorative frame, inner-to-outer data traversal; each ring traverses eight clockwise sectors, reading left/high nibble first. The two terminal positions carry a byte. Each terminal has 16 possible slots (four tangential × four radial). See the embedded JavaScript functions `layout`, `point`, `bound`, `nibPos`, `render` and `readRaster` in the standalone HTML for exact geometry and shape warping. The header is also visual geometry, not SVG metadata.

40-byte big-endian header:
- 0–3: ASCII VW3!
- 4: density index (6,10,16,24,32 rings); 5: shape index; 6: deflate flag; 7: reserved
- 8: panel index, zero-based; 12: total panels
- 16: original envelope byte length; 20: packed length; 24: original envelope CRC-32
- 28: panel piece length; 32: piece CRC-32; 36: header CRC-32 over bytes 0–35
- 40 onward: packed slice. Extra artwork symbols repeat packet bytes and are ignored outside the declared piece.

Concatenate ordered pieces, inflate zlib DEFLATE if indicated, validate original length and CRC-32/ISO-HDLC, then parse an envelope: 4-byte big-endian JSON metadata length, UTF-8 JSON, exact original binary bytes. Metadata contains format, creators, filename, MIME, and kind. No network required. Format identifier, reading direction and nibble calibration are visible; an unfamiliar AI is not guaranteed to infer all geometry or zlib from image alone.

Estimated slot separation in mm is not a verified minimum stroke width. SVG export is vector art, not embroidery machine stitch instructions. Use the whole square panel, straight-on, sufficient resolution. Export PNGs at the indicated profile size; use SVG rasterization or direct PNG for reading. Import of arbitrary outlines from VW2 is not implemented in VW3 (VW2 remains available); custom central ornaments are supported.

## Verification, local development
- 5,000-character multilingual nonrepeating synthetic fixture: 5,751 source UTF-8 bytes, 4,735 packed bytes, 2 panels. Rendered as 6500px PNGs; recovered in reverse order exactly. CRC FB0B932A.
- Default small text artwork and grayscale slate hex regression: pixel recovery pass.
- 1 MiB randomly generated binary: byte-for-byte packet reconstruction across 201 panels; entire binary was not rendered as thousands of pixel tiles.
- Corrupted packet CRC rejected.
- A private song-text demo was tested from its full-resolution PNG, including 27° rotation and grayscale conversion after locator correction. Private song content is not stored in this repo.
- Browser/target-device UI delivery remains untested; execution in local Node with Sharp-rendered SVG pixels validates the rendering and decoding core, not browser UI workflow.
- Independent unassisted AI interpretation, perspective distortion, blur/compression, physical textile and engraving, and user aesthetic approval remain open. Do not claim the complete multimodal mission is fulfilled.

## Use
Download/open standalone HTML locally in a recent browser. Paste text, forge, inspect and verify displayed pixels. Export SVG or PNG; for multiple panels export all via ZIP batches. In Read artwork, select one or more full panel files; SVG is rasterized, PNG read directly. Recover original file only once all pieces pass checksums. Use the errata control to export failure reports.

Best Build Wins.

## Independent reader test, Dec 29 follow-up

Claude and Grok recognized structure but did not recover the user-tested image. Grok read the footer yet did not know the geometry. An independent [Python raster decoder](vw3_decode.py) implements the same visible glyph geometry using Pillow and NumPy. It requires the original square raster image and no message, seed, or hidden SVG data. Tested on a new 10-ring lotus test vector: 4,000 and 2,048 px recovered exactly (CRC 89714048); 1,024 and 512 px rejected. This is a measured limitation of this fixture, not proof that Grok received a downscaled image. Blind AI-readable bootstrap and low-resolution recovery remain open.

## Actual transmitted artwork and reader handoff

See the [cumulative transmission log](VAELTHARYN-WEAVE-TRANSMISSION-LOG.md) for actual user-supplied WebP, SVG and saved-page tests, including failed dense-image recovery. The [reader quickstart](VW3-READER-QUICKSTART.md) corrects the obsolete `main` branch link. Tool-assisted pixel recovery is established for those passing specimens; unassisted model readability remains open.
