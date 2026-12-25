# OniFanz triptych sheets

Each file packs one three-panel triptych from the Wildy's Hideaway games room into a single
image, so the world downloads one sheet instead of three pictures.

- `north.png` is the set by the pool table and `west.png` the set by the visitor board,
  left to right as they hang.
- Don't edit these files by hand. They are built from the single images in
  `image-pool/special-posters/OniFanz/` by `scripts/build_triptych_sheets.py`, and the
  "Build triptych sheets" workflow rebuilds them whenever one of those images changes.
- To swap a picture, replace the single image under the same file name. To use a new file
  name, change it in the script as well.
