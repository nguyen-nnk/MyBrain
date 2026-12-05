# Eden V05.1 — Production-Optimized Package

This is a cleanup pass on V05 intended to be the handoff package for the next visual-LED animation step.

## What changed from V05
- Removed tiny isolated alpha specks across layer, visible-mask and reconstruction-mask files.
- Added **Stream_Surface_Flowable_RGBA** that already excludes exposed rocks for safer water animation.
- Added grouped motion mattes under `10_Animation_Config/` for synchronized gust logic.
- Updated `manifest.json` with practical motion recommendations for the next clip.
- Kept the original Eden image intact. **No image generation / no generative redraw** was performed in V05.1.

## Important production rule
`05_Preview/Framing_Trees_Removed_Review.png` remains an R&D proxy only. Do not use it as a visible plate in the final clip.
For the final animation, keep the framing trees visible and animate foliage/water/light using the cleaned masks.

## Recommended animation stack
1. Sky clean (static)
2. Cloud scroll under framing trees
3. Landscape behind frames (static base)
4. Rigid wood layers (static)
5. Canopy and fine-foliage layers (gust-driven)
6. Flowers / shrubs / foreground plants (gust-driven)
7. Waterfalls and stream surface (segmented flow)
8. Optional highlights / foam / dust motes / dappled light

## Notes for next render
- Move **only foliage**, not trunks.
- Run gusts in waves using `Gust_Phase_LeftToRight.png` + the four wind-group masks.
- Use `Stream_Surface_Flowable_RGBA.png` together with `04_Motion_Mattes/Flow_A..E` and `Stream_Exposed_Rocks_Keepout.png`.
- Clouds should scroll continuously behind the top framing trees.
- If adding falling leaves, emit them only from canopy groups; keep count sparse.

## Remaining caveats
- Full hidden-geometry reconstruction behind the two large framing trees is still not production-final.
- Fine branch/leaf extraction is improved but not hand-painted perfection.
- If future access to true generative inpainting becomes available, use the masks in `09_Inpaint_Inputs/` as the starting point.