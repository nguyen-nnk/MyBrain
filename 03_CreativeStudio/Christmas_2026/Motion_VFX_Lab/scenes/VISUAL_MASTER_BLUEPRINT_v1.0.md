# Visual Master Blueprint v1.0 — DRAFT
2026-12-05 | G0/G1 → G2 | Pending owner / director / operator approval.
## Evidence and boundaries
Source: user-provided [2026] KỊCH BẢN - HCGS_ MỖI GIA ĐÌNH LÀ CỘNG ĐOÀN THỪA SAI(2).pdf, 16 pages, chosen as working copy, revision status not confirmed. Summary only, no private script or master images published. Script pp. 1–16: 30–35 min, 12 scenes + finale, ~70 actors, two Masses 24 Dec. Art constraints from ../Visual_LED_Moodboard/MASTER_PROMPTS.md: Sacred Cinematic Sublime / Grandeur without glare, readable lower-middle actor zone, no unapproved redesign. Nine image intake: scenes/MASTER_KEY_INTAKE.md. Act boundaries provisional: MK01–08 cover scenes 1–7; MK09 represents 11–12 only. Scenes 8–10 and finale not yet mapped to approved artwork. Keep Act III palette / image-language independent. No new images or video in this stage.
## Architecture
Narrative timeline != visual state machine != production order. L=indefinite ambient loop; H=hold/low-motion state; E=one-shot event; T=transition; F=static emergency fallback; states may reuse same file, no obligation to render a new clip for each cue. Breakpoint = explicit logical point/state at which operator can wait or exit, not arbitrary freeze in violent motion. Events never repeat automatically. All cue identifiers and estimated module durations below are proposals, not locked timings.
## Mapping
| Script scene | Master | Proposed states | Trigger / reason | Gap |
|---|---|---|---|---|
| 1 creation (pp2–3) | MK01 Eden | ED-L01 lush ambient, optional ED-H01 | dance / song | new layer maps |
| 2 temptation (pp3–4) | MK01 | ED-L01 or ED-H02 restrained | dialogue; no snake asset duplication | actor blocking |
| 2→3 fall (p4) | MK01 | ED-E01 fall → ED-L02 altered garden | Adam eats fruit; script thunder and lighting change | separate derived look pending approval; synchronize LX, avoid LED strobe |
| 3 exile (pp4–5) | MK01 | ED-L02, ED-T01 exit | Adam/Eva leave; narration | exact ending state |
| 4 Cain/Aben (p5) | MK02 | CA-H00 offering start, CA-E01 acceptance → CA-L01 contrasting fire, CA-E02 dim/hold | Cain offers first, then Aben; Aben lifted; music/lighting darkens at conflict | supplied key already shows asymmetric fire; neutral starting plate if needed, verify altar sides with director |
| 5 deliverance (p6) | MK03 Egypt, MK04–06 sea | EG-L01 optional prologue; RS-L01 shore; RS-T01 part; RS-L02 crossing; RS-E02 close; RS-H03 quiet/dim | two separate raised-staff cues, crossing, pursuit, thanksgiving | Egypt insertion is proposed (scene begins at sea in script); post key is climax, not looping endpoint |
| 6 golden calf (pp6–7) | MK07 Sinai | SN-L01 camp; SN-E01 optional light response → SN-H01 | physical calf prop, ~45s dancing, Moses breaks tablets | no digital calf duplicate, coordinate LX |
| 7 Isaia (p7) | MK08 | IS-H01/IS-L01; IS-E01 light opens then out | prophecy ends, stage light opens then fades | no animate unidentified bright valley line as water |
| 8–10 (pp7–12) | pending | placeholders only | Elizabeth/Annunciation flashback; journey; lodging/birth | await Act III masters; do not infer visuals |
| 11–12 (pp12–13) | MK09 representative | NT-L01 sky; NT-E01 annunciation to shepherds (optional localized light) → NT-L01; NT-E02 guiding star emphasis optional | angel appears; Magi point to star | same key may suffice; verify actor positions and approved style |
| Finale (pp14–16) | pending | FN-H01/L01 placeholder | gathering, narration variants and song | await approved art; preserve both Mass variants |
## Cue contracts
Cue sheet: CUE_BLUEPRINT_v1.0.csv. Every row specifies script anchor, manual GO trigger, entry/exit state and fallback. Operator determines timing with stage manager, not an invented fixed 30-min timecode. No automatic event on elapsed ambient time. 45s dance is the one explicit duration in this segment; don't assume all shows identical.
- Transition must accept any permitted loop phase. Test phase 0%,25%,50%,75% and random GO. Options: continuous live compositor with state interpolation; exported bridges with phase matching; a short phase-neutral transition/occlusion; intentional lighting-motivated cut. Never require entire 16–20s loop before urgent cue unless approved. No general morph of mismatched geometry. End one-shots into stable loop or hold, not return to pre-event state.
- For exact synchronized events, a manual GO starts LED and sound/LX by operator or shared show control if supported; define cue pre-roll, latency and recovery in rehearsal. No assumption about playback software, frame accuracy or multiple output layers. Test actual software before committing to implementation.
- Fallback: approved master still per scene, emergency dark/neutral state only with stage-manager approval. Operator can stop event, hold or skip to next safe state. Never let missed event retrigger by itself. Distinguish blank LED from stage-light blackout.
## Transition register
T-ED-CA: fall alters Eden before geographical cut; use narration-driven dark/lighting bridge. Preserve Eden geometry until exit; no tree-to-rock morph.
T-CA-EG: temporal/spatial ellipsis; dust / lighting cut candidate. Egypt optional during narration or pursuit only if director approves.
T-EG-RS: warm dust → cool maritime storm; atmosphere bridge vs intentional cut; not forced morph.
T-RS-OPEN: high risk. Compare key horizon, left rock forms, camera perspective, seabed opening. Shared plate / intermediary water geometry / water occlusion candidates; preserve approved endpoints or flag mismatch. Actual opening must read clearly, not reverse a closing clip.
T-RS-CLOSE: high risk. Start from open loop at variable phase, inward movement with collision/spray, pass through MK06 peak, then end in quiet/dim state. MK06 not an endless drowning loop. No added graphic harm.
T-RS-SN: thanks and stage lights fade, then camp; script-based motivated transition. No water-to-mountain morph.
T-SN-IS: after tablets event, stage light dims; mountain camp to valley, quiet space for Isaia.
T-IS-III: prophecy light opens then fades; handoff only, pending Act III image keys. No redesign based on MK09.
## Motion grammar (not fixed numerical specs)
ED: shared gust field, rooted plant stiffness gradient, canopy-shadow correlation, water flow by bend and rocks, stable sun reflection, limited pollen. CA: anchored flame, buoyant smoke, embers with lifetimes, independent combustion, localized warm light, distant waterfall. EG: rigid buildings, cloth anchored at poles, low sand transport and haze, no figure morph. RS: ocean swell vs shore runup; constrained water walls with internal flow, foam/spray/mist, distinct irreversible part/close event. SN: anchored tent cloth, valley dust, multi-depth clouds, restrained summit light. IS: static terrain, slow atmosphere and soft light. NT: sparse temporal brightness variation, fixed star geometry, independently warm lamps, prevent pixel-scale flicker. Reuse technical methods, not palettes or masks.
## Research and decision gates
1. Cue/transition feasibility: inspect real playback capabilities and benchmark arbitrary-phase transition with simple test plates, not production artwork. Sources to research: official playback documentation for actual installed system, stage show-control reference examples. Do not pick software by assumption.
2. Red Sea geometry and fluid references: before/open/close correspondence; real shoreline and plunging wave footage, NVIDIA GPU Gems water & caustics, Valve SIGGRAPH flow maps, Houdini whitewater. Evaluate flow/advection vs hybrid I2V vs constrained 3D; test small crop and one short transition. No claim of CFD if only 2.5D.
3. Eden pilot: existing skills + targeted study of meadow wind, fine leaf deformation, reflection under ripple; rebuild mattes for new master. Verify still reconstruction, anchored rigid regions, seam motion, stage visibility. Do not reuse old 3:2 coordinates.
4. Shared FX research: fire/smoke/ember, cloth/dust, layered cloud/light, star twinkle. Find licensed or reference-only examples, extract frame comparisons, identify method and failure modes. Document source URL/date/license, observed evidence, implementation, A/B tests and actual limits. Only progress to full render after approval.
## Production acceptance
- Preserve master crop, silhouette, material, scene-specific look, rigid geometry and actor safe zone. Stage safe zone is provisional until blocking and pixel map supplied.
- Alpha channel vs luminance explicit; stress-test displaced boundaries and clean plate; no opaque full-frame mask interpreted as matte. No false claim of generative inpaint or exact hidden geometry.
- Loop: sequential decode all frames, measure seam versus typical adjacent-frame differences in moving and static ROIs, visual playback of repeated loops, no freeze/ping-pong for directional flow. Compare Eden V05.2 historic seam 0.8775 vs 0.1105 median (not acceptable proof).
- Cue: repeatability, GO midloop, early/late actors, hold extended 60s, one-shot runs exactly once, end settles, abort/recover, fallback available. Test both Masses.
- LED: native canvas / refresh / playback FPS / codec / color range / max luminance / stage sightline and rehearsal not confirmed. Avoid flashing or crushed blacks, test tiny stars, smoke banding, oversaturation, highlights. Do not choose final export settings yet.
## Next gate
Owner review of proposed cue mapping and Red Sea transition risk. Then targeted R&D / small transition lab; Eden production pilot after motion blueprint approval. No generation or spending credits without user instruction. Record checkpoint after each approved gate.
