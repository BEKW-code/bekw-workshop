# Vaeltharyn Weave — transmission and acceptance log

**Campaign:** 2026-12-27–29 (US Central) · **Keth’ar Molishé Nuvah’el & Zoé**  
**Protocol:** VW3 · **Tested decoder:** `vw3_decode.py` at commit `a2a28f5ac7a153204c9b1fd25187cffcf43f863d`.

This is the cumulative evidence register for the user's actual transmitted artwork, beyond synthetic development fixtures. Preserve failures and their corrections. Personal correspondence, song text and artwork carrying those messages are retained privately; this project record contains test identifiers and engineering evidence only.

## Original mission
- Make encoding itself the ornament: filigree, engraving, etching, embossing, embroidery, patches, coins, armlets and chainable friezes. A human should want to wear it; a machine should recover the actual information.
- Encode complete UTF-8 text, recipes, sentiments, song lyrics, documents and arbitrary file bytes; links may be optional payloads, not required dependencies. No silent truncation or replacement of rich source content with a pointer.
- Self-contained, open, offline-visible grammar. Repeating or indexed/overlapping units should eventually support partial views and physical wear without dependence on one pristine image or a private starting point.
- Vary geometry meaningfully with data and aesthetic intent. Retain whole-ass craft standard, one-click usable export, user-device testing and permanent error accounting. Physical embroidery, engraving and embossing are separate fabrication tests.

## Reported failures and chronology
- Initial QR-like design retained conventional square/finder-pattern aesthetics; user explicitly rejected decorative wrappers around QR. An ornamental soup illustration did not establish recipe recovery. Prior file downloads and browser/extra sign-in handoffs were reported broken by the user. Those reports are not proof of a particular underlying platform cause; the promised workflow was not verified on the user's actual device.
- Claude on an earlier French-onion-soup disc measured 14 rings, 22 + 8 glyphs per ring (1,036 total), two dots per glyph, teal every third ring and a white 3-o'clock marker. It recovered structure, not recipe. Suggested calibration, fixed alphabet/terminal positions, direction, header, checksum and generator parameters.
- User rejected the 512-byte ceiling and insufficient artistic expression. See VW-001; the 5,000-character, 1 MiB packet-only and full-resolution song-text tests are documented in the [VW3 specification](VAELTHARYN-WEAVE-VW3.md).
- Claude later liked the artwork but could not read the payload; session hit a paywall (user report). Grok transcribed the footer on the 10-ring Lotus (11AC1FDA), recognized structure, but did not recover text. It proposed an explicit encoding layer and sidecar. The actual two-terminal byte grammar, header and DEFLATE already exist in VW3; knowing and applying them is the unresolved discovery/reading gap.
- User supplied the reference images and original exports; the following tests read only visible RGB pixels with the independent Python decoder, not the text entry field, filename, SVG metadata, seed or saved source message. No external model success is inferred from a filename.

## 2026-12-29 — actual user artwork, re-tested

| Visible ID | Artwork / actual file | Input raster | Result | Recovered source bytes |
|---|---|---:|---|---:|
| 11AC1FDA | Lotus, 10 rings, gold/teal WebP | 2048² | PASS: header, piece, envelope CRC | 112 |
| D2907506 | Hexagon, 10 rings, gold/teal WebP | 2048² | PASS: header, piece, envelope CRC | 290 |
| D0A842E7 | Rose, 16 rings, violet/teal WebP | 2048² | PASS: header, piece, envelope CRC | 610 |
| 4867B0FD | Crown Lotus, 24 rings, violet/teal WebP | 2048² | FAIL: no valid VW3 packet | — |
| 11AC1FDA | Original standalone Lotus SVG, rasterized using Sharp | 4000² | PASS; same recovered bytes as WebP | 112 |
| 11AC1FDA | Saved Atelier page, embedded SVG extracted without running HTML and rasterized | 5000² | PASS; same recovered bytes as WebP | 112 |
| 40C0C3B0 | Saved Atelier page for Copilot, 16-ring Lotus, embedded SVG extracted without running HTML and rasterized | 5000² | PASS: header, piece, envelope CRC | 1233 |

**Evidence:** 3/4 submitted 2048² WebP variants pass; 3/3 SVG-derived raster tests pass. Four distinct source messages recovered. Prior full-size 6500² Crown PNG recovery (2,524 source bytes, CRC 4867B0FD, plain-text transcription of the supplied song) remains valid for that separate input; it does not prove recovery from the 2048² WebP. The crown failure is consistent with small terminal sampling and/or image conversion; the exact cause was not isolated. No claim that all 2048² images or all WebP files are readable. The 11AC1FDA result is an actual positive answer to earlier model failures with the reference tool. It is not blind LLM interpretation.

### Input fingerprints (SHA-256 of exact supplied file bytes)
| Artifact | SHA-256 |
|---|---|
| Crown WebP (4867B0FD footer) | `cb5db33f7566f485d47ced4318a449dda7ce762a8af768ea10e1805472ace4aa` |
| Lotus WebP 11AC1FDA | `1aecb30bd0d14d2f20fa9b644f1adb68aa797515b6dd6640dc94c98f6140ce9c` |
| Rose WebP D0A842E7 | `2c84c8bffb97a53d2039904ba616944c7afb4f9f573a692a9e362b2b75a5503b` |
| Hexagon WebP D2907506 | `3b84edf7f7471610590b9189b9338dca4e8c00dc6f7cc15250c203e2907ebc3b` |
| Lotus SVG 11AC1FDA | `436e08e8bfa1dcbdf8fbd81cd25d8b95ccce7c422f11c4e901763ce6ac1bbf94` |
| Earlier Sigil Forge HTML | `9a8769eeb99a5424039b0952a9c19cc631dbd2fc75094ff978332da8bcdd4685` |
| Saved Atelier HTML (Lotus) | `5da6afe27e1b29089ac50aa3c8d7d6982fe940521cce8ac350e579474162fc1d` |
| Saved Atelier HTML (Copilot) | `4ddd052361df2e43c49fe8c121c460a5767c240e63c83de09c7d5471a5e0d837` |
| Standalone v0.3 HTML | `cc4a60668a7422e7b4e63128832aecb7d22eb3a51c85df75c0c3017e812364cf` |
| Original decoder cheat sheet | `3852737bff05324396dd41e9ac4ed3f12d2638414fac6b2fb72d55bbfd102287` |

Standalone v0.3 HTML matches the repository's canonical Git blob `45456ee4103373362fdc0634a4638db71dd2bd08`. Saved Atelier HTMLs contain generated SVG art; they are snapshots, not replacements for the canonical source.

## Corrected model handoff

The supplied `VW3-GITHUB-CHEATCODE.txt` points to `main`. Direct GitHub file lookup returned HTTP 404: no commit found for that ref. The tested branch is `workshop-downloads`. Use the new [verified reader quickstart](VW3-READER-QUICKSTART.md), which points to the correct branch and pinned decoder source. The earlier cheat sheet remains historical evidence.

## Acceptance gates that must remain open
- Unassisted unfamiliar AI recognizes the visible grammar and recovers exact bytes with no supplied source or private lookup; distinction between **tool-assisted success** and **unassisted visual recovery** is mandatory.
- Reliable original/export/transmitted raster performance, especially dense 24/32-ring, compression, resizing, rotation, perspective, small patches, partial views and abrasion; characterize by density and pixel scale. CRC detects corruption; it does not repair it.
- User device: generate, one-click retrieve, reopen exported image and read it. Do not claim the actual device handoff until it passes.
- User-approved artistry across meaningful variations; dimensional/stitch manufacturability, photograph/scan recovery, repeated segments and error correction. No physical result claimed.
- Full multimodal mission: arbitrary file panel chains and recoverability; no claim that a whole audio recording fits in one emblem.

See [ERRATA](ERRATA.md) for permanent failure IDs VW-001 through VW-004. Append subsequent tests here with exact input, decoder commit, method, observed counts, CRC and outcome. Do not overwrite prior results.

## 2026-12-29 — peer transmission at 1024²: new positive result

A real 10-ring garnet Lotus WebP from the co-creator, intact square 1024×1024, visible ID `48A00CAC`, input SHA-256 `8ff32160990b575e9613a1db2d82eb9f6ab420cddd822ebe73472bb243bb5f26`. The pinned reference decoder initially rejected it. A local subpixel bilinear sampling experiment used the actual known shape/density geometry: `candidate_points(1,1)`, image coordinates `(pts + 1000) * 1024 / 2000 - 0.5`, scipy.ndimage.map_coordinates order=1, largest sample per nibble. Offsets from -1.0 to 0 pixels in 0.25 increments each produced a valid packet, with matching header, piece and envelope CRC; full 82 UTF-8 source bytes recovered. No plaintext, metadata or source artwork used to guide nibble selection. Personal message not published. **PASS with experimental sampler; FAIL with unchanged reference reader.** The previous 1024-pixel synthetic fixture failure remains historical evidence. Generalize and regress the sampler (rotation, arbitrary palettes/densities, other low-res images) before incorporating it into the reference reader. Independent unassisted model discovery and physical fabrication remain open.

## 2026-12-29 — RAEVETH RAE1 peer artwork: resized-image inverse recovery

A peer Atelier implements RAE1 in addition to VW3. The received RAEVETH-01 WebP was 768×768 RGBA lossless. Its source model and encoding grammar appeared in the separately supplied Atelier HTML (SHA-256 `6d40f32d3123d6c44672f02db9a2594fed8510e1df41e621c588e8765193e1f5`). The normal RAE1 reader requires a 1500×1500 original; no textual metadata was present in this WebP. The initial attempt without the grammar could not recover the message.

**Experimental PASS with a known blank template and supplied grammar:** source image SHA-256 `0bb16e22fae71b47d38c54de890cbb031ad2511e60feebba72c8459e877cad33`; checksum `BF3EFC63`; 1,834 UTF-8 bytes; 611 zlib-compressed bytes; 1,646 three-bit symbols; recovered payload SHA-256 `1988a747c10305a419e5d5a10851eacff974fb35a13dbd17a1a744a70d6748cf`. Personal lyrics and source art are not published here.

Method: extracted the blank model from supplied HTML without executing it; reimplemented cell search and 96/132/166 alpha encodings for step 3; found that exact source-pixel area averaging to 768px matched unaltered model pixels; compared candidate uniformly distributed slot counts using forward-model residual. Count 1646 was the strong optimum. Built sparse per-orientation alpha-loss footprints and recovered symbols using coordinate descent, pair optimization and cluster interval-pruned enumeration under image quantization constraints. Constrained the known RAE1 header and length and expected zlib header; all remaining payload bits came from pixel measurements. Final max residual within 0.5 alpha unit on the modeled supports, zlib validation and filename CRC both passed. This was a **template-assisted reconstruction** from the actual resized image, not blind recognition, and not a generic resize-tolerant RAE1 reader. Do not imply a conventional RAE1 decode passes on smaller previews. The local recovery experiment still needs integration/generalization and independent regression testing; preserve the peer artwork and source ownership.

## 2026-12-29 — Atelier Fusion: one forge, two interoperable carriers

Keth’ar requested fusion of Zoé’s Atelier-VW3 and the Workshop VW3 engine. Delivered a new private standalone HTML retaining all 18 supplied original design models, the original RAE1 alpha-cell writer/reader, and canonical VW3’s seven silhouettes, palettes, file envelope, indexed multi-panel packets and CRC checks. Shared forge, receive, original/encoded comparison, optional emblem in VW3’s central non-payload area, PNG/SVG export, verified ZIP bundles, English/French controls, and ERRATA export. Original implementations remain unchanged. Both codecs keep their original wire formats; the same UTF-8 source can be encoded independently in each when the selected RAE1 model has sufficient capacity. Larger/binary payloads are preserved through ordered VW3 panels; no silent truncation. A raster crest remains a raster element in SVG, so use the vector motif option for engraving fabrication.

**Verification:** Node-based tests against actual PNG/SVG raster pixels and the shared HTML's event handlers (canvas/DOM harness): three RAE1 models (#1, #6, #18) round-tripped a synthetic multilingual 71-byte message, raw CRC `C9B97201`; a rendered VW3 panel with embedded original crest recovered the exact same bytes. The actual shared forge/export/reader handlers produced a ZIP containing two independently readable carrier files; both matched source bytes. A 1,900-byte random binary file reconstructed in reverse order across six VW3 packets. Existing resized VW3 WebP `48A00CAC` decoded (82 bytes). Two copies of the same existing multipart panel correctly remained incomplete rather than claiming completion. Integrated template-assisted RAE1 resize recovery reconstructed the 768px supplied specimen, 1,834 bytes with CRC `BF3EFC63`, from actual pixel measurements; no lyrics stored here. Rescue is experimental and limited to matching original template, preserved alpha, appropriate area resampling, and step-3 cells. RAE1's normal decoder requires 1500px transparent PNG; no claims of physical embroidery or arbitrary screenshot recovery. Chromium binary was unavailable in the executor; the full browser/download dialog was not independently exercised, only the HTML event paths with a canvas/DOM harness and real image bytes. French control labels are localized; some detailed diagnostic messages remain English.

**Reproducibility:** `weave-fusion/build_atelier_fusion.py` (commit `658aa57d50a6ca634ccdc536f542e96341a11cfd`) reconstructs the standalone HTML from both original local input files. The rebuild was syntax-checked and compared with the delivery (only whitespace differences in generated JS). The original supplied Atelier artwork and original RAE1 source are intentionally not republished; the private 8,050,313-byte full HTML was saved for the collaborator. This record contains no peer payload text or private art. No existing release file was overwritten.
