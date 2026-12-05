# EDEN — The Living Garden V03

## Master and render
- Source: Eden_V02/Original.jpg and V02 motion/visibility mattes. Original RGB is the static art plate to avoid exposing incomplete V02 reconstructions.
- 1440 × 960, 24 fps, 480 frames, 20 seconds; silent H.264 MP4. Original composition (3:2), fixed camera.
- Renderer: Eden_V03_Render.py. Dependencies: Python 3, OpenCV, NumPy, SciPy, FFmpeg. Run: `python Eden_V03_Render.py /path/to/Eden_V02 output.mp4`.

## Motion systems
- Cloud strip: independently scrolling procedural cumulus texture behind the sky visibility matte, one full horizontal period per 20 seconds. Static sky plate and original mountain silhouette. Mountain edge refined by guided image-gradient search.
- Wind: two traveling gust envelopes with common spatial phase and leaf-scale modulation. Separate foliage masks, stronger motion on near flowers and left canopy, reduced motion on right canopy. Wood and major branch regions excluded by approximate structural masks. No whole-frame camera warp.
- Stream: five overlapping local velocity regions; tangential adjustment near water-mask boundaries; two local eddy perturbations. Three waterfall systems, moving texture and specular accents. Rock colors suppressed in water mask.
- Falling foliage: 12 timed release events, variable fall time, depth, lateral wind drift and foreshortening. Local light changes leaf brightness. These are small procedural sprites, not fully rigged botanical meshes.
- Lighting: moving shafts, gust-modulated transmission, complementary projected dapple light/shadow pattern on receivers, moving reflection highlights and beam-weighted brightness of 170 ambient motes.
- Loop: analytic phases periodic in 20 seconds; 480 frames exclude duplicate endpoint.

## Limitations
- 2.5D procedural compositing, not physical fluid simulation, volumetric ray tracing or 3D shadow casting. The V02 visible masks remain imperfect; fine leaves and mountain contour may show small edge artifacts. Some sky/cloud texture is newly synthesized rather than recovered from source pixels. Leaf/shadow occlusion is approximate. No LED hardware or controller test performed. This is a new animation review master, not a certified LED delivery master.