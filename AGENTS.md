# Agents: Asanova

- **Ports.** Only 9350 to 9374 (this project's block, inside the font projects' 9300 to 9399): 9350 demo, 9351 browser tests, 9352 pictures, 9353 and up for anything else and for worktrees. Every server names its port explicitly.
- **Licence.** SIL Open Font License 1.1. Every outline is an original centre line in `sources/build.py`. No outline comes from any other font, Microma JP included.
- **The fonts are built, never edited by hand.** `pnpm build` writes the four files in `fonts/`, and CI refuses a commit whose fonts differ from the build.
- **No glyph changes until a person has chosen it from a picture.** Show Regular and Bold on one baseline, beside related kana and in words, with the voiced and halfwidth forms. A drawing that was approved stays as it is unless a change is asked for.
- **Approved drawings.** Low arcs for ノ, フ, ハ and メ, twin curves for ヨ and ョ, and the full top bar of ヌ.
- **Letters that go together.** B, P and R are each one stroke that starts free at the top left. J is L mirrored, 9 is 6 turned half a turn, and F has E's top; `sources/geometry.py` holds these three. Q is O with a tail, and & is one line that never crosses itself. Change one of a pair and the other changes with it, in both weights.
- **Commits carry a person's name, never a tool's.** No co-author trailer naming a model or tool, and no tool or model name in a commit, pull request, code, comment or doc.
- **Versions.** `package.json` holds the version. The build puts it in the fonts, `CITATION.cff` and the dated changelog repeat it, and the release tag is `v` followed by it.
- **Checks.** Run `pnpm build`, `pnpm proofs` and `pnpm check` in the Python environment before pushing. Stage files by name.
- **Releases.** Pushing a version tag publishes to npm from `release.yml`. The first publish of the package needs the maintainer's own login.
