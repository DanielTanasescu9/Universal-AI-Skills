# Build tools

Requirements: Python 3.9+ and PyYAML (`pip install pyyaml`).

## Where to edit
| What | Edit here | Never edit |
|---|---|---|
| A skill's own content | `skills/<name>/` | — |
| Shared rules for all skills | `shared/STANDARDS.md` | `references/standards.md` inside a built skill |
| License (Apache 2.0) and NOTICE | `shared/LICENSE`, `shared/NOTICE` | the copies in `build/` or `dist/` |
| OKF script (okf, validate, visualize) | `shared/scripts/bundle_tool.py` | per-skill copies |
| Lesson renderer (both K12 skills) | `shared/scripts/lesson_render.py` | per-skill copies |

Which shared file goes into which skill is set in `tools/build_config.json`.

## Commands
```bash
python tools/check.py            # lint all skills (errors fail, warnings track quality work)
python tools/check.py -v okf     # one skill, every warning
python tools/build.py            # check + build dist/<name>.zip, the full bundle and SHA256SUMS
python tools/verify.py dist      # check files against SHA256SUMS (--sums PATH for the official copy)
python tools/verify.py --rebuild --sums PATH   # rebuild from source and compare with official checksums
```
Outputs:
- `dist/<name>.zip`: one skill (upload as-is to Claude or ChatGPT; ChatGPT rejects multi-skill archives)
- `dist/UNIVERSAL_AI_SKILLS-<version>.zip`: all skills in one archive (for download and GitHub releases, not for a single ChatGPT upload)
Builds are reproducible: the same sources always give the same checksums.

## Releasing (manual upload)
First release of v2 only: in your existing clone of the v1 repository, keep v1 reachable before replacing it:
```bash
git pull
git tag v1-final && git push origin v1-final
git rm -r -q .                      # remove the v1 files from the working tree (history and the tag keep them)
# copy the v2 repository contents (this folder's root) into the clone, then:
git add -A && git commit -m "Universal AI Skills v2.0.0"
```

Every release:
1. Set `VERSION` (for example `2.0.0`) and run `python tools/build.py`.
2. Copy `dist/SHA256SUMS` to the repository root and commit it with the source.
3. Tag and push: `git tag v2.0.0 && git push && git push origin v2.0.0`.
4. On GitHub: Releases › Draft a new release › choose the tag › attach every file in `dist/` (65 zips) and `SHA256SUMS` › Publish.
   With the GitHub CLI instead: `gh release create v2.0.0 dist/*.zip SHA256SUMS --title "v2.0.0" --notes-file CHANGELOG.md`
5. Check: on a fresh clone of the tag, `python tools/verify.py --rebuild --sums SHA256SUMS` must report 0 mismatches.

Users verify with the steps in the README section "Release integrity".
