# Mobile accessibility preview — 2026-12-06

Patrik explicitly authorized fixing mobile readability/targets, overflowing labels and English accessibility names, and publishing an updated public preview. Production/domain/DNS changes remain forbidden.

At widths up to 700px the overview uses full-size numbered area buttons. Detail navigation provides the same area choices in an expandable menu. The original diagrams remain available at a readable scale in a horizontally scrollable region with a visible instruction; tapping a work item brings its question into view. Desktop compositions and content are preserved.

SVG labels wrap using measured Arial text width with an internal margin, including long words. All 81 labels in both languages were checked against their containing rectangles in Chrome. Toolbar accessibility names follow the current language. Mini-map questions/names use the same visible hover/focus tooltip; dark print colors are normalized to a light paper palette.

Expected preview HTML SHA-256: `34f323336240dbd22565a43acaf5b95f785cafbe511a5cd13dc399d5f7ae8730`.

Package this changed candidate with:

```sh
python3 scripts/prepare_release.py HEAD --expected-sha256 34f323336240dbd22565a43acaf5b95f785cafbe511a5cd13dc399d5f7ae8730
```

The default still enforces the original baseline. The explicit hash only permits preparing this preview artifact; it grants no production authorization. Clean archive rebuild, committed dist match and repeatability remain required. No merge or automatic deployment is configured.
