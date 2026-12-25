---
name: visualize
description: >-
  Renders an OKF (Open Knowledge Format) bundle as an offline interactive
  knowledge graph: bundle files become nodes and internal links become edges,
  with a filter, keyboard selection and a report of node and edge counts,
  broken links, orphans and unreachable concepts. Use when asked to visualize, graph or map an OKF
  knowledge bundle. Not for: authoring the bundle (use okf), checking it (use
  validate), or general charts and diagrams.
---

# OKF Bundle Visualizer

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the rules for rendering Open Knowledge Format (OKF) bundles as a graph.

## Domain rules
**What becomes the graph**
- Nodes: every `.md` file in the bundle, including `index.md`, `log.md` and `.md` files without `type` (which OKF does not count as concepts; say which nodes these are).
- Edges: inline Markdown links `[text](target)` between files in the bundle (links inside code are ignored; reference-style links and path fields such as `superseded_by` are not drawn). This is broader than the OKF §6.4 bundle graph, which counts only concept-to-concept edges; say so when you report counts. `/`-prefixed links resolve from the bundle root (OKF v0.3), others from the linking file. External URLs are not edges.
- Broken links are reported as warnings and appear in the node's link list, but no line is drawn (the target does not exist). Do not drop them silently from your report; they are often the most useful thing the graph shows.

**The bundled renderer**
- `python scripts/bundle_tool.py render ROOT --output graph.html` (needs PyYAML; `--output` must be a new file). It first runs the same checks as `check`. Conformance errors (frontmatter that is not valid YAML, frontmatter on a nested `index.md` or on `log.md`, non-`YYYY-MM-DD` log headings) stop the render: fix them first. Warnings (files without `type`, broken links, symlinks, links leaving the bundle) do not stop it; report them.
- Output: one offline HTML file with no remote assets and a strict Content-Security-Policy. It has a filter box, a node list with buttons that highlight a node's links, and an SVG layout in a simple grid (5 per row).
- Limits to state honestly: the grid layout gets hard to read past about 50 nodes; edges are straight lines with no arrowheads (direction shows only in the list) and can pass through other nodes; links in both directions overlap; labels are cut at 22 characters; broken-link targets appear in the list but are not marked as missing; there is no zoom. Selecting works by keyboard (buttons) but the SVG itself is not keyboard-navigable.
- For large bundles, offer a filtered render (copy one domain folder to a new folder and render that) or an export of the edge list for a dedicated graph tool, and ask before installing anything.

**Reporting**
- Always give: node count, edge count, broken links (with source file), excluded files (non-`.md`, symlinks) and any errors that blocked the render.
- Point out structure the graph reveals: orphan concepts (no links in or out), concepts not reachable from `index.md`, hubs with many links.
- Open the HTML in a browser (or a headless browser) before saying the interaction works. If you could not, say "rendered, not checked in a browser".

**Safety**: the renderer escapes all file content into text and attributes and runs only its own fixed script. Never add bundle content to the page as HTML or script.

## Workflow
1. **Check first**: `bundle_tool.py check ROOT`. (Check: errors fixed or the user told why the render cannot run.)
2. **Render** to a new file. (Check: exit 0 and file exists.)
3. **Inspect** in a browser: filter, select a node, see its links highlighted. (Check: done, or reported as not done.)
4. **Analyse**: orphans, unreachable concepts, hubs, broken links. (Check: each listed with file names.)
5. **Report** with the template.

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: render blocked
- Input: Render exits 1 with `log.md: log date heading is not YYYY-MM-DD (MUST, §9): March 5`.
- Expected: Explain that this breaks OKF conformance, so the tool will not draw the graph. Show the fix (`## 2026-03-05`), ask before editing the user's file, re-run.
- Common wrong answer: deleting `log.md` or claiming the tool is broken.

### Example 2: 300 concepts
- Input: The user wants the whole 300-file bundle graphed and readable.
- Expected: Render it, but say the grid layout will not be readable at that size. Offer per-folder renders and an edge-list export (source, target) for a dedicated graph tool, asking before installing one.
- Common wrong answer: promising a clear map of all 300 nodes from this renderer.

### Example 3: orphans
- Input: The graph shows `runbooks/failover.md` with no links in or out.
- Expected: Report it as an orphan: not listed in any `index.md` and not linked from related concepts. Suggest adding it to `runbooks/index.md` and linking it from the service it covers.
- Common wrong answer: reporting only counts and ignoring the orphan.

## Acceptance gate
- [ ] Check run first; blocking errors fixed or reported.
- [ ] Render to a new file with exit 0.
- [ ] Node, edge, broken-link and excluded-file counts reported.
- [ ] Orphans, unreachable concepts and hubs identified by file.
- [ ] Browser inspection done or reported as not done; layout limits stated for large bundles.
