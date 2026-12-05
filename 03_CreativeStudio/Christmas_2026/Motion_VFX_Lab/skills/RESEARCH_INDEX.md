# Research index — provenance and continuation
Snapshot 2026-12-05. Links inherited from prior research discussion, not freshly revalidated in this backup. The three datasets below were supplied by the user and analyzed in R&D. The fluid sources are study leads, not completed experiments. Check current availability, licenses, and actual content when reopening; do not claim permission to redistribute or train models.

## Layer reference datasets: analyzed
| ID | Source | Files archived | What was learned | Limits |
|---|---|---|---|---|
| REF-01 | [Forest Animation with Parallax Effect — ArtStation](https://www.artstation.com/marketplace/p/m9DWb/forest-animation-with-parallax-effect-2d-planes-to-animation) | 6 `parrallex-2-*.png`, `parrallex-2-fullset.tif`, `0001-0190.mp4` | Soft alpha, overlapping foliage, atmosphere, 2D planes and parallax | Missing layer 5; filter layer 3 alpha zero; actual project blend/transform unavailable |
| REF-02 | [LudicArts — Free Valley Background](https://opengameart.org/content/free-valley-background), Franco Giachetti | 5 `Background_Layer_0*.png`, `Background_Layered.png`, help text, shortcuts | Cropped layer placement, depth, overlapping geometry | Y offsets fitted, not author metadata; shortcut license inconclusive |
| REF-03 | [Digital Moons — Parallax Forest](https://digitalmoons.itch.io/parallax-forest-background) | 10 numbered PNG and `Combined background - Blue.png` | Physical anchoring, soft alpha, distant atmosphere, particles by depth | Composite differs under Normal Alpha; original blend/grade unknown |

Exact measured tables, assumptions, stress test: `Environment_Layer_Decomposition_SKILL_v0.2.md`. Actual supplied files and generated review sheets in optional archive. No blind model benchmark or training performed.

## Layer / matting / reconstruction: optional future research
- [Qwen-Image-Layered](https://github.com/QwenLM/Qwen-Image-Layered), [weights](https://huggingface.co/Qwen/Qwen-Image-Layered): layer decomposition model candidate, not installed/tested in Eden lab.
- [RevealLayer research lead](https://arxiv.org/abs/2605.11818): occlusion-aware reconstruction lead mentioned previously; verify title and content before relying on it.
- [Rafael Falconi — Creating a Misty Forest](https://www.artstation.com/marketplace/p/w2pqr/advanced-techniques-of-digital-matte-painting-creating-a-misty-forest): paid matte painting course lead, not purchased/studied.

## Fluid and ocean research: proposed
| Topic | Source | Research question / intended test |
|---|---|---|
| Wave motion | [NOAA — Waves](https://oceanservice.noaa.gov/facts/wavesinocean.html) | Wave propagation vs particle transport; breaking and scale, not whole-wall translation |
| Multi-scale waves | [NVIDIA GPU Gems, Effective Water Simulation from Physical Models](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-1-effective-water-simulation-physical-models) | Separate low-frequency mass and small-scale surface movement; T01/T02 |
| Flow maps | [Valve — Water Flow in Portal 2, SIGGRAPH 2010 proceedings](https://advances.realtimerendering.com/s2010/index.html) | Multi-phase advection without reset, local speed, foam alignment |
| Whitewater | [SideFX Houdini Whitewater](https://www.sidefx.com/docs/houdini/fluid/sopwhitewater.html) | Separate foam/spray/bubbles, emission, transport and dissipation; T03/T04 |
| Caustics | [NVIDIA GPU Gems, Rendering Water Caustics](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-2-rendering-water-caustics) | Refracted light, coherent receivers, avoid arbitrary glow; T06 |
| Footage lead | [Waves Breaking on Sea Rocks](https://www.pexels.com/video/slow-motion-footage-of-waves-breaking-on-sea-rocks-2681574/) | Impact source, spray lifetime, rock holdout |
| Footage lead | [Splashing Waves in Slow Motion](https://www.pexels.com/video/splashing-waves-in-slow-motion-14979266/) | Particle motion and foam |
| Footage lead | [Seashore Waves Crashing Close Up](https://www.pexels.com/video/seashore-waves-crashing-close-up-slow-motion-15317071/) | Local currents and breakup |

The NOAA URL is a suggested primary-source entry point; not a recovered exact citation. No new web retrieval or footage analysis done in this backup. Select references after inspecting the new master. Record factual observations and measurements separately from artistic decisions.


---

Bạn đang tiếp quản Environmental Animation & VFX Lab của dự án Visual LED Christmas 2026 (Dumps_ass). Tôi gửi bộ sao lưu vì chat cũ có thể hết context. Đọc 00_START_HERE.md và checkpoint/CURRENT_STATE.md mới nhất, sau đó đọc SKILL v0.3 và ANIMATION_AND_RND nếu làm layer/motion. Ưu tiên quyết định mới nhất của tôi, phân biệt quan sát, thử nghiệm, đề xuất và phần đã duyệt. Đừng giả định bạn có toàn bộ lịch sử chat hoặc đã xem file không được cung cấp.

Giữ hai chat độc lập; không gộp Mission Control. Giữ tinh thần lab: brainstorm kỹ trước khi chọn cách, học từ tài liệu chuyên nghiệp và reference thật trên Internet, reverse engineering có bằng chứng, thử cục bộ, kiểm định mỹ thuật và kỹ thuật rồi mới production. Kế thừa bài học Eden, không lấy mask/tọa độ của Eden cũ áp vào ảnh mới. Không tự bật tạo ảnh/video hoặc tốn credit. Không tự thay đổi master đã duyệt. Tập trung loop ngắn + transition + breakpoint/cue theo diễn viên cho hoạt cảnh 30 phút; không dựng một video AI dài 30 phút.

Hãy recap ngắn 5 mục: mục tiêu, quyết định đã duyệt, gate hiện tại, blocker/unknown, bước tiếp theo. Kiểm tra file thật cần thiết trước khi làm, không hỏi lại thông tin có sẵn. Nếu đã nhận master key thì bắt đầu intake/brainstorm; nếu chưa, không tự generate. Cập nhật checkpoint sau mỗi gate và sau các quyết định quan trọng để lần chuyển chat sau giữ được tính liên tục.
