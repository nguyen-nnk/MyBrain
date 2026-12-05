# Environmental Animation & VFX — Skill bridge v1.0
Status: knowledge transfer from Eden R&D, plus proposed research roadmap. Not a trained model or universal engine.

## 1. Eden lab retrospective (old master, not production)
| Version | Work / observation | Lesson and remaining risk |
|---|---|---|
| V01 | 15 layers binary partition, static exact match | Puzzle != independent scene layers. Overlap and alpha support missing. |
| R&D 01–03 | Three supplied parallax sets, 21 PNG total, alpha/overlap, composite and stress tests | Keep occlusion coverage, soft alpha, depth, pivot; not every pixel is a separate object. See v0.2 for data and assumptions. |
| V02 | 17 RGBA, local fill, horizontal 32px overscan, ±24px stress | Composite MAE 0.253/255 reported; no holes does not imply good hidden geometry. Mirror padding not true outpainting. Clouds/mountain contaminated. |
| Alive 16s, V03 | Motion prototype and 20s gust/pollen/water system | Need directional cloud scroll, shared wind, right canopy restraint, separate water zones. Shadow and light causality matters. |
| V04 | 24 layers, 35 mattes, rock keepout, five flow zones | Separate by motion/material, not only depth; static MAE 0.0824 reported, still proxy reconstruction. |
| V05 | 28 layers incl. framing wood/foliage | Full framing-tree removal proxy poor, no verified AI inpaint. Keep static occluder and constrain motion. |
| V05.1 | Speck cleanup, groups and animation config | Critical bug: grayscale PNG converted to RGBA then alpha read = 255 all canvas. Old group masks/flowable RGBA invalid; rebuild from grayscale sources, use corrected masks or verify inputs. Avoid deleting real tiny leaves blindly. |
| V051 video | 16s, 1920x1280, 25fps, 400 frames | Original as base + local warp, not fully independent 28-layer compositing. QC reported seam MAE 1.1541 vs adjacent median 0.1368 at half res. Not perfect. |
| V052 video | Selected flowers rustle, local colored pollen, lighter ground and upper corners | Latest lab candidate, not user-approved final. Pollen `val` computed but not applied to overlay color, fade bug; inspect before reuse. QC previously based on selected frame seeks; full sequential decode needed. |

## 2. What the user liked/disliked and what to preserve
- Eden tests promising overall, not a final production deliverable. User values organic movement, not a collection of unrelated effects. Earlier layers were clumsy; V05.1 was relatively strongest base at that stage, still incomplete reconstruction. Feedback: clouds must pass behind trees, not wobble; right trees too strong; leaves move only, trunks stay; gust has coherent local range; water subdivided around rocks; dust shows sunbeams; occasional falling leaves; leaf shadows respond; chosen flower clumps rustle once each and colored pollen puffs drift with wind; lift two dark ground shadows and two top sides slightly. Apply these as taste/physics principles, not mandatory effects on other scenes.
- Never redraw full master instead of requested layer extraction; do not start image/video generation during brainstorm. Tool/compute limitations are real: earlier Magnific premium auto layers/inpainting blocked, local model weights unavailable then. Re-evaluate current availability only if needed, don't claim always unavailable. 

## 3. Motion recipes (implemented approximately on Eden; improve per scene)
### 3.1 Wind
Use shared smooth spatiotemporal gust field G(x,y,t), e.g. periodic moving Gaussian envelopes plus low baseline. Drive nearby leaves, shrubs, flowers, particles, shadow with common G and local delay/phase. Use anchor weights taper from zero at root/branch to maximum at tips, material/rigid keepout, crop-specific warp. Microflutter small amplitude, larger clusters slower. Guard both source/destination; edge matte should be re-evaluated after warp. Reject whole-trunk rocking, rubber geometry, synchronized global oscillation. V03 proposal base left 2–4px/peak 6–8 at 1920px, right ~70–80%, foreground tips 6–10px; scene-specific starting ranges only. 
### 3.2 Sky/cloud
Clean sky plate + real cloud strip or extracted texture with decontaminated matte, behind mountains/canopy. Advect one direction using periodic tile or two-phase crossfade, sufficiently long spatial coverage; evaluate hidden area. Cloud phase blend may ghost, do not assume scroll is physically exact. Keep mountains rigid. Avoid ping-pong or wobble.
### 3.3 Water
Stream: direction/speed map for local zones (Eden A plunge pool, B upper bend, C rock channel, D shallow bend, E foreground). Preserve shadowed water and bright water, holdout exposed rocks and bank, tangent velocities near obstacles, local eddies, foam/highlights and depth. Sample valid water only, multi-phase advection with temporal reset hidden in crossfade. Keep static low-frequency structure, advect texture cautiously; don't label optical illusion CFD. Waterfall strips independently downward, spray/foam at base, specular response to light. Test ROI, inspect flow direction, avoid obvious periodic repeated texture or smearing.
### 3.4 Lighting and shadows
Light source and receiver masks; soft volumetric shafts follow canopy/cloud transmission; dappled patterns move from same wind driver, no ground displacement. Lift only too-dark areas to recover texture, preserve contrast. Warm sunlight with aurora-like *motion*, not literal neon aurora. Dust density/visibility based on depth and beam, not global glitter. Shadow approximation from projected mask is not physically ray-traced. Avoid harsh strobe and global exposure flicker.
### 3.5 Particles
Distinct emitters: ambient dust, flower pollen, falling leaves, water droplets/spray. Pollen: emit selected blooms at local event, matching color, dense near source then disperse, smooth fade in/out, no visible animal unless requested; multiply alpha/intensity by life envelope (fix prior bug). Dust sparse, illuminated in shafts; leaves originate from visible canopy, tumble, settle/occlude naturally. Water droplets ballistic/drag/turbulence, not same trajectories as pollen. Seed randomness for deterministic previews; particles wrap or resolve naturally at loop boundary. Avoid sudden spawn/delete.
### 3.6 Periodic render
Frame sampling t=i/N (no duplicate endpoint). Integer-cycle functions or true texture periodicity; maintain continuity of derivative. One-shot events not forced periodic except ambient events resolving before seam. Compute adjacent/seam metrics on decoded frames and ROI; visually watch multiple repeats. Encode no audio by default for LED. Keep camera locked unless specifically approved.

## 4. Red Sea / fluid backlog (PROPOSED; not implemented)
Previous brainstorm on old `Stormy Red Sea Passage.png` 1536x1024: two water walls kept apart, left curling/plunging-like wave, right cascading wall, rigid rocks, wet seabed central path open, storm sky + warm light from above right, sea spray and mist. Symbolic goal deliverance not uncontrolled tsunami. Old image is reference only; new master may change all geometry. Three conceptual states before parting/open path/closing, 20s ambient proposal; actual cues need script confirmation. 32 layer proposal was illustrative, not a target.
Research gaps: real ocean wave motion (surface wave vs current, scale/depth, breaking), flow maps and multi-phase texture advection, whitewater (surface foam, spray, bubbles, mist), water optics (transmission/refraction/reflections/caustics), layered storm clouds and light scattering. Study sources and footage listed in RESEARCH_INDEX; verify current links/licensing when used. Constrained water wall is artistic constraint, not natural wave type. Do not claim a natural stable wall simulation.
Material map candidates: alpha, depth relative, normal/curvature estimate, flow, foam, emission, transmission, collision/holdout, dissipation, passage safe zone. Single RGB image cannot recover exact depth/normal/optical components; approximate and label.
Motion Lab plan:
- T01 curl left crest: internal curved flow, subtle silhouette movement, foam peels off, large mass stable. Fail if whole wall rocks or collapses in ambient.
- T02 right cascades: independent falling streaks, varied speeds, gravity downward, not scrolling a single curtain. 
- T03 rock collision: current splits at rocks; foam/splash emit from actual contact, path remains open; rigid motion zero.
- T04 whitewater: surface foam transported, spray ballistic with drag, mist drift/dissipate, depth/occlusion; no arbitrary white dots or full-screen haze.
- T05 clouds: behind wave silhouettes, light transmission tied to gaps, no unrelated flash or timelapse unless approved.
- T06 optics: test specular/refraction/caustic approximations within water/receivers; coherent source, preserve geometry. 
- T07 integration: continuity of field drivers, cue path safe zone, watch 3 loops and transitions. First run short crops, then integrated preview, then full render.
Footage categories: plunging wave/barrel; crest foam; rock impact; wind spray; cascading sheet; shallow backwash around rocks; storm cloud motion; shafts in mist. Compare frame pairs, optical flow reliability, particle lifetimes, reference morphology. User has not yet approved research on new master; no new footage downloaded in snapshot.

## 5. Other scenes: knowledge gaps not yet resolved
Cain–Abel: acting-driven cue pacing and low-motion shadow atmosphere. Egypt: architecture holdouts, cloth flags, heat/dust/fire if source supports. Exodus: wind/sand/cloud, path transition; fluid if Red Sea. Nativity/Incarnation: star, glow, low-light atmosphere, meaningful sacred transitions; user is still resolving master visual language. Do not invent definitive motion before inspecting new masters. 

## 6. Magnific prompt direction (only when explicitly chosen)
Image-to-video from approved master. Describe shot lock, composition/geometry preservation, primary action + secondary effects causality, direction & temporal behavior, constraints, loop/end state. Start with compact prompt focused on signature. Model features/limits/duration/aspect/credits vary; check actual tool/account before calling; no generation in brainstorming. If negative prompt supported, specify no camera drift, morphing rigid objects, warped terrain, flicker, unwanted characters/text, reverse water, abrupt resets, extra smoke, overdone particles. Test economical preview, compare A/B, hybrid repair if needed. Long detailed prompts may reduce adherence; don't use old model list as current availability. No guarantee seamless loop or pixel exactness. 


---
