# VW3 — reader quickstart

Read a Vaeltharyn Weave from the actual image. No private key, seed, generator state, metadata or original message is needed. The decoder measures visible RGB pixels.

- [Standalone Python decoder (working branch)](vw3_decode.py)
- [Pinned tested source](https://github.com/BEKW-code/bekw-workshop/blob/a2a28f5ac7a153204c9b1fd25187cffcf43f863d/vw3_decode.py)
- [Protocol and geometry](VAELTHARYN-WEAVE-VW3.md)

1. Save the Python decoder locally as `vw3_decode.py` from the correct branch, `workshop-downloads` (not `main`).
2. Obtain the actual full square image file. Prefer original full-resolution PNG. The supplied 2048px WebP images have mixed results, not a universal guarantee. If only SVG is available, rasterize the trusted SVG at an adequate resolution. Do not execute a supplied webpage to read a saved artifact.
3. Install Pillow and NumPy if needed: `python -m pip install pillow numpy`.
4. Run `python vw3_decode.py image.png --out recovered.bin` (use the actual filename, including WebP if applicable). For multiple panels, pass each image before `--out`.
5. A valid header, piece CRC and assembled-envelope CRC are required. Read the recovered original bytes as the declared file type. If the decoder rejects the image, report that failure and request a better copy; do not guess.

**Read direction:** white pearl at 3 o'clock; rings inner to outer, clockwise across eight sectors; left terminal high nibble, right terminal low nibble; each terminal uses one of sixteen slots in the 4×4 grammar. This is actual byte notation, not color-based binary or an external-link lookup. The complete layout math is in the source. DEFLATE and the envelope are processed by the reader.

See [transmission log](VAELTHARYN-WEAVE-TRANSMISSION-LOG.md) for actual artwork test outcomes, including the dense Crown WebP failure.
