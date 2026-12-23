# Contributing

Use Python 3.12, Node 24 and the pnpm version in `package.json`.

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
pnpm build
pnpm proofs
pnpm check
```

`pnpm proofs` shapes text with Raqm, which needs the FriBidi library. On a Mac,
run `brew install fribidi`, then
`export DYLD_FALLBACK_LIBRARY_PATH="$(brew --prefix)/lib"` before the proofs.
The script stops if Raqm is missing, because the kerning would differ.

## Changing a drawing

- Edit the centre line in `sources/build.py` and rebuild. Never edit a font file.
- Show the old and new drawings in Regular and Bold on the same baseline, beside
  related kana and in words. Include the small, voiced and halfwidth forms. A
  person chooses from that picture before the drawing is accepted.
- Commit the fonts, `metadata.json`, `unicode.json` and the proofs with the source.
- Include `OFL.txt` with any copy of the fonts.

## Versions

Use `MAJOR.MINOR.PATCH` in `package.json`. The build writes it into the fonts.
Give the changelog entry and `CITATION.cff` the same version and the release date.

- A patch fixes packaging, metadata or documentation.
- A minor release adds characters or features, or revises drawings or spacing.
- A major release changes a file path or the family name, or removes characters.

The tag is `v` followed by the version. Pushing it runs the checks and publishes
to npm. Attach the fonts, `OFL.txt`, the character PDF and the ZIP to the
GitHub release.
