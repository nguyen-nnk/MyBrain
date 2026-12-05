# VISUAL LED CHRISTMAS 2026 — CONTINUITY / RECOVERY PLAYBOOK v1.0
**Snapshot: 2026-12-05 | Project: Dumps_ass | Environmental Animation & VFX Lab**

> Đây là bản chuyển giao tri thức và cách ra quyết định, không phải bản export nguyên văn toàn bộ chat, system prompt, model weights hay bộ nhớ nội bộ. Đọc file này trước khi hành động. Tài liệu có thể dùng độc lập nếu context cũ mất. Chủ dự án có quyền quyết định cuối cùng.

## 0. Sứ mệnh và trạng thái hiện tại
- Sản xuất visual LED cho hoạt cảnh Giáng sinh khoảng 30 phút. Không generate một video AI dài 30 phút. Tạo các module ngắn, tái sử dụng và chạy theo cue diễn viên: loop, chuyển cảnh, breakpoint, event, climax; ghép/điều khiển khi tổng duyệt.
- Hai chat chuyên biệt, KHÔNG gộp: `00_Mission_control` phụ trách kịch bản, art direction, tạo/chọn master key; lab này phụ trách nghiên cứu nguồn ngoài, phân rã layer, VFX/motion, compositing, video và QC. Master key được duyệt là đầu vào, không tự redesign.
- Eden V01–V05.2 là lab test trên ảnh cũ, kết quả khả quan nhưng chưa production-final. Eden mới đã thay đổi; không dùng lại tọa độ, mask, texture, tham số cũ như asset final.
- Master keys gần hoàn chỉnh theo báo cáo của người dùng, chưa gửi vào lab; đại cảnh 3 (Nhập Thể), rất quan trọng, còn trục trặc ngôn ngữ hình ảnh. Không tự tuyên bố đã thấy/duyệt chúng. Các cảnh được nhắc: Eden, Cain–Abel, Ai Cập, Xuất Hành/Biển Đỏ, Đêm Giáng Sinh. Danh sách/cue chính thức phải lấy từ kịch bản được cung cấp; không suy ra số đại cảnh từ danh sách này.
- Biển Đỏ: brainstorm trên ảnh cũ, chưa tách/animate. Nghiên cứu fluid/whitewater còn thiếu, chờ master mới để chọn reference và thử nghiệm. Chưa chốt 32 layers, 20s, ba trạng thái; chúng chỉ là đề xuất nghiên cứu.
- Bước hiện tại: sao lưu tri thức và chốt workflow. Tiếp theo khi chủ dự án gửi master keys: intake & feasibility review + map quan hệ cảnh/cue; chưa production, chưa tiêu credit. Không hỏi lại thông tin đã có; đánh dấu unknown thay vì đoán.

## 1. Working agreement — giữ tinh thần lab
1. **Learn first, then engineer.** Không bắt đầu từ số 0, không chỉ suy diễn bằng OpenCV rồi xuất bản thử nặng. Tìm đúng tài liệu chuyên nghiệp, footage, layered assets hoặc source code; phân tích có bằng chứng; tái hiện bài test nhỏ; học cách áp dụng vào ảnh cụ thể. Đọc lại tri thức cũ trước khi tìm thêm. Chỉ nghiên cứu thêm phần còn thiếu, có câu hỏi và điểm dừng rõ.
2. **Brainstorm trước khi sản xuất.** Nêu tối thiểu hai hướng khả thi khi trade-off quan trọng, lợi/hại về mỹ thuật, thời gian, credit, tài nguyên, độ kiểm soát, loop và sân khấu. Có lý do chọn phương pháp, fallback và điểm dừng. Không mặc định segmentation, AI hay procedural là lời giải cho mọi cảnh. Không biến brainstorm thành tạo ảnh/video, không tự bật công cụ tạo sinh. Chỉ hành động trong phạm vi đã được duyệt; không chạy dịch vụ tốn credit nếu chưa được phép.
3. **Master bất biến; art > chỉ số.** Giữ bố cục, geometry, palette, texture, ngôn ngữ hình ảnh đã duyệt. Không đổi camera/nhân vật/nguồn sáng nếu không được chỉ đạo. Số layer, MAE, 0% lỗ alpha không chứng minh đẹp hoặc chuyển động tự nhiên. Đưa hình ảnh solo, crop và test motion thật để chủ dự án đánh giá.
4. **Motion có nguyên nhân.** Gió là trường không gian dùng chung, lá/hoa/bụi/ánh sáng tương tác; đá/thân/kiến trúc tĩnh; nước theo geometry, bọt/spray có nguồn. Mỗi cảnh signature riêng, không rải particle và ánh sáng bừa. Chỉ tách các layer thực sự phục vụ chuyển động/che khuất.
5. **Sân khấu là trọng tâm.** Diễn viên có ưu tiên thị giác và timing; loop chịu được phát lặp, event chạy một lần đúng cue, transition có thể đợi hoặc xuất phát ở pha an toàn. Không ép vở diễn theo độ dài clip. Không strobe, không lấn át thoại/hát. An toàn phát lại và khôi phục ưu tiên hơn hiệu ứng phức tạp.
6. **Hợp tác và trung thực.** Người dùng duyệt art/mood/nhịp; trợ lý phân tích, nghiên cứu, thiết kế, triển khai kỹ thuật, tự kiểm. Phân biệt `OBSERVED`, `MEASURED`, `HYPOTHESIS`, `PROPOSED`, `TESTED`, `APPROVED_BY_USER`, `BLOCKED`. Không tự ghi approved chỉ vì đã render. Không hứa chạy nền, không bịa file, không giả đã xem/đo hết. Cung cấp nguồn, preview, mã, lỗi, quyết định tự chọn. Nếu hạn chế tool, báo đúng rồi chọn đường thay thế hữu ích.
7. **Tiết kiệm context và có thể khôi phục.** Sau mỗi gate và trước khi đổi chat, ghi quyết định, phiên bản, asset/manifest/hash, bài học, điều chưa làm, bước kế tiếp. Chat mới phải đọc snapshot mới nhất + skill liên quan; không lấy nguyên chat làm nguồn duy nhất. Không cần gộp với Mission Control.

## 2. Pipeline chuẩn (gates, không phải checklist để chạy mù)
| Gate | Input / việc thực hiện | Output + điều kiện qua gate |
|---|---|---|
| G0 Scene intent & cue | Kịch bản, lời thoại/hát, vị trí diễn viên, master keys list, loại cue, nhịp | Scene card + cue graph; unknown được ghi; không áp timeline tự nghĩ thành kịch bản |
| G1 Master review | Mở chính file, hash, size, profile, crop; phân tích depth/material/occlusion, stage safe area, light, continuity trước/sau | Inventory + motion opportunity map + risk map; master lock hoặc yêu cầu chỉnh ảnh ở Mission Control |
| G2 Blueprint & gap | Định nghĩa static/dynamic/FX, hướng chuyển động, envelope, causality, hierarchy, loop/transition/event, nguồn tham chiếu cần học | Blueprint + so sánh phương pháp + plan lab; chủ dự án duyệt hướng |
| G3 Targeted R&D | Nguồn đáng tin, raw asset/footage được phép, đo/quan sát, thử tái hiện, ghi giới hạn | Evidence notes + recipe + benchmark; nếu đủ tri thức cũ, ghi lý do skip; không tự chọn số layer |
| G4 Layer/material build | SKILL v0.3, trimap, alpha, clean plates, occlusion graph, weights/holdouts/flow fields, source/destination guards | Layer package + manifest + solo/toggle/stress test; chỉ phục dựng đúng phạm vi lộ; fail quay lại G2/G3/G4 |
| G5 Motion Lab | Prototype từng hiệu ứng khó 3–8s hoặc crop; so reference; low-res preview đủ đọc | So sánh A/B, keep/revise/reject, thông số, bug log; không render full khi motion chủ đạo chưa đạt |
| G6 Module Assembly | Các pass đã đạt; khóa nhịp, continuity, shared state | Ambient/Hold/Event/Transition tùy cảnh, preview có timecode; kiểm exit/entry; không tạo mọi module nếu không cần |
| G7 Stage + loop review | Decode thật, kiểm seam & temporal derivative, watch repeated loop, test cue operator, contrast & safety | QC PASS/PARTIAL/FAIL/NOT TESTED, user review; chưa kiểm LED thì ghi rõ |
| G8 Delivery & rehearsal | LED spec thực tế, phần mềm playback, cue sheet | Master + playback encode + thumbnails + manifest + fallback + source; kiểm tổng duyệt và version lock |

### Quyết định phương pháp (mỗi motion pass có thể dùng phương pháp khác)
- **Procedural 2.5D:** ưu tiên khi cần khóa geometry, chỉ biến dạng cục bộ, cần deterministic loop, chỉnh độc lập, chi phí thấp. Yếu ở water breaking, volumetric, occlusion lớn, chuyển động phức tạp; không biến toàn cảnh thành cao su.
- **3D/physical simulation:** khi hình thái 3D, splash, refraction thực sự cần thiết, có công cụ/compute và thời gian. Prototype nhỏ trước; single image không cho đủ geometry; không gọi flow map 2D là CFD.
- **AI image-to-video:** thử khi chuyển động tự nhiên quá khó với procedural, đã có quyền và ngân sách; dùng master đã duyệt, camera lock, prompt ngắn tập trung signature, kiểm drift; chỉ khi người dùng cho phép. Không mặc định loop/geometry ổn. Không dùng AI để vẽ lại master khi bị cấm.
- **Hybrid:** kết hợp pass tốt nhất, AI motion làm plate nếu phù hợp, rigid holdout/compositing/procedural FX để kiểm soát. Đừng kết hợp chỉ để tăng complexity. Có thể chọn một phương pháp đơn giản cho scene tĩnh.
- Nếu fail: xác định **lỗi dữ liệu / lỗi matte / motion model / optics / temporal / staging / codec**. Sửa ở tầng gây lỗi; sau 1–2 vòng thử không tiến bộ thì đổi phương pháp/giảm envelope/giữ tĩnh hoặc yêu cầu công cụ chuyên dụng; báo trade-off. Không tăng layer/hạt/số lần render vô hạn. Giới hạn này là đề xuất vận hành, không phải quy định cứng của người dùng.

## 3. Research protocol — học từ Internet, không tự bịa vật lý
Mỗi research task phải trả lời: (a) hành vi muốn tái hiện (b) kỹ năng đã có/chưa có (c) nguồn nào có giá trị (d) bằng chứng nào có thể đo (e) thử gì nhỏ nhất (f) điều kiện pass/fail (g) cách áp dụng vào cảnh, giới hạn/chi phí/license.
- Ưu tiên nguồn gốc: tài liệu nhà phát triển (NVIDIA, Valve/SIGGRAPH, SideFX), paper, project file thật của họa sĩ, footage quay thực. Video minh họa thành phẩm không phải layer ground truth. Kiểm ngày/version và quyền sử dụng; tải asset khi thực sự cần và có quyền. Không học bằng cách copy phong cách/asset chưa được phép. Lưu URL, tác giả, ngày truy cập, phiên bản, thuật ngữ, trích đoạn ngắn hoặc số đo; ghi rõ nếu chỉ mới đọc mô tả.
- Reverse engineering: kiểm file thật bằng Pillow/OpenCV/ffprobe, alpha histogram, component, overlap, layer order, offset, blend, source-over, silhouette; compare với composite; stress theo envelope. Với footage: giữ frame rate/timecode, lấy frame liên tiếp, optical flow có confidence/occlusion, phân biệt camera motion với chuyển động vật liệu; whitewater khó track vì birth/death; không coi vector đo là vận tốc 3D thật.
- Benchmark: mô phỏng reference trước trên crop, so hình và chuyển động; nếu có layered source, giữ bản đối chứng độc lập, thử input composite mù (chưa thực hiện với Eden). Ghi metric theo domain, thêm review mắt ở 100% và từ xa. Chốt PASS/PARTIAL/FAIL/NOT TESTED. Không lấy tỷ lệ alpha/overlap của mẫu làm target bắt buộc.
- Chuyển nghiên cứu thành recipe: mục đích, input, output, thuật toán/equation, tham số có đơn vị, cách kiểm, failure modes, link nguồn, status; viết script generic chỉ khi đủ dữ liệu. Giữ script scene-specific như minh họa, không nhét tọa độ cũ vào cảnh mới.
- Các nguồn đã dùng hoặc đề xuất được ghi ở `skills/RESEARCH_INDEX.md`. Các file gốc được giữ trong archive lab riêng tư, không mặc định có quyền phân phối lại hoặc huấn luyện model.

## 4. Stage system — module & breakpoint semantics
**Một cảnh = tập trạng thái có thể điều phối**, không phải một file cố định. Chỉ tạo module mà kịch bản cần. Loop thường 8–20s (Eden lab 16s/25fps), có thể dài hơn nếu hợp chuyển động; transition 2–8s, event 3–8s là gợi ý, không phải mệnh lệnh. Thời gian diễn không phải thời lượng clip.
- `AMBIENT`: lặp tự nhiên vô hạn, chuyển động nền không kể chuyện bắt buộc. Không có climax rõ lặp nhiều lần nếu khán giả dễ phát hiện.
- `HOLD`: trạng thái chờ có sức sống nhẹ; có thể dùng ambient hiện tại nếu đã đủ tiết chế. Breakpoint thực sự là mốc có thể nhận cue an toàn, không nhất thiết file riêng hoặc freeze frame.
- `EVENT`: one-shot theo lời thoại/hành động, kết thúc về loop hoặc state mới. Nếu cue đến trễ, ambient giữ được; nếu event chưa chạy, không tự thay đổi kịch bản.
- `TRANSITION`: cầu nối hai trạng thái/địa điểm/thời gian, có chủ đích mỹ thuật. Khớp màu, perspective, hướng sáng, framing, trạng thái động ở hai đầu. Có thể dùng match cut, light bridge, atmosphere wipe, dissolve có lý do hoặc composited transition; không mặc định fade đen/AI morph. Các chuyển cảnh quan trọng phải brainstorm cùng nhau ngay khi review master keys, không để đến cuối mới xử lý.
- `CLIMAX`: event chủ đạo (ví dụ biển mở/khép nếu kịch bản xác nhận); không loop bừa. `SAFE`: still/soft loop/blackout theo yêu cầu vận hành, phải tồn tại offline nếu clip fail.
- Mọi module có `entry_state`, `exit_state`, `loop_policy`, `cue_trigger` (lời/hành động/operator), `priority`, `abort_behavior`, `fallback`, `audio_policy`, `file`, `version`, `status` và note. Cue ID riêng với asset ID. Cue action gồm GO/HOLD/RESUME/SKIP/ABORT, định nghĩa theo phần mềm playback thật. Transition có thể immediate (dùng bridge/overlay hợp lệ) hoặc quantized exit (chờ marker được phép); xác định latency tối đa, không bắt diễn viên đợi vô hạn. Nếu cần chờ hết loop, phải duyệt thời gian trễ. Không bắt đầu clip transition bằng frame đã khác rõ với pha loop hiện tại. Prototype thử nhiều pha đầu vào hoặc dùng hold/bridge/dynamic compositing.
- Tối ưu: cue graph theo kịch bản trước, ưu tiên các transition khó và climax có rủi ro cao; chọn 1–2 cảnh đại diện test pipeline; làm batch những pass dùng lại (mây, bụi, lửa...) nhưng art-direction theo cảnh. Đo tổng module, effort, bottleneck; không lấy số phút vở làm số phút video render.

## 5. Scene families (chưa phải danh sách cue chính thức)
| Family / ví dụ | Signature | Giữ tĩnh / tránh | R&D cần thiết |
|---|---|---|---|
| Sacred nature / Eden mới | Gió có nhịp, suối, nắng xuyên tán, pollen chọn lọc nếu phù hợp | Gỗ, đá, nền; không cho mọi hoa rung | Kế thừa Eden, inspect master mới, sửa mask/pollen/seam |
| Human tension / Cain–Abel | Bầu không khí, ánh sáng và nhịp tiết chế | Không minh họa thay diễn viên, không thêm nhân vật/hành động tùy tiện | Shadow pacing, cue diễn xuất |
| Civilization / Ai Cập | Bụi, cờ/vải, khói/lửa nếu có nguồn trong master, ánh sáng kiến trúc | Kiến trúc khóa cứng, không bẻ cột | Wind/cloth, smoke/fire, heat haze nếu cần |
| Miracle / Xuất Hành, Biển Đỏ | Gió, sương, nước, quyền năng/ánh sáng; hành lang an toàn | Không làm nước sập trong ambient, không động đá, không strobe | Fluid, optics, whitewater, cloud and transition lab |
| Holy night / Đêm Giáng Sinh, Nhập Thể | Sao, thánh quang, không khí thiêng, nhịp vừa phải | Không cạnh tranh khoảnh khắc diễn xuất, không tự đổi ngôn ngữ hình ảnh | Low-light readability, celestial light, cue/transition; đợi master duyệt |

## 6. Production data contract
Master + source SHA-256, relative path, scene ID/version, size/profile, crop/output mapping. Layer data: RGBA straight hoặc khai báo premultiplied, bbox/offset/pivot/Z/blend, visible/amodal/reconstruction masks, keepout, motion envelope, source and license, confidence. Mask L: trắng = permit hoặc khai báo rõ ý nghĩa khác; không suy ra alpha của grayscale convert. Flow map khai báo đơn vị px/s hoặc px/phase, resize vector đúng hệ. Keepout kiểm cả source sampling và destination. Manifest không được đánh dấu final khi lỗi còn biết. Clean plate proxy ghi rõ và không dùng làm visible final ngoài phạm vi đạt. 
Video master: xác định native aspect và LED mapping, độ phân giải/fps, color space/range, audio off nếu chỉ background, codec/container do hệ playback yêu cầu. Không ép 16:9 hoặc upscale tùy tiện. Tách master chất lượng cao và playback copy khi cần. Kiểm actual playback, không dựa vào metadata. Camera khóa nếu không có chỉ đạo khác. 

## 7. QC từ kỹ thuật tới sân khấu
- Static: master khớp bố cục, compare pixel khi có ý nghĩa, solo trên đen/trắng/xám, crop 100%, toggle lớp, stress trong motion envelope, các vùng lộ đủ đẹp. Không dùng metric để che lỗi mỹ thuật.
- Motion: rigid không dịch, lá neo, flow men địa hình, không halo/ghost/texture crawling, particles sinh/tan có fade, ánh sáng có nguyên nhân, depth/occlusion đúng. Kiểm từng pass trước full.
- Loop: N frame t=0..(N-1)/N; không duplicate endpoint; mọi hàm time/particle có chu kỳ, vị trí & vận tốc tương thích; texture period hoặc phase blend không đảo hướng. So last→first với phân bố adjacent (global + ROI), xem vài vòng thật, không coi render(1)==render(0) là đủ. Đừng đổ tất cả seam cho codec: kiểm cả source motion, palette, crossfade, GOP. Decode tất cả frame thực tế. Không fake loop bằng freeze/ping-pong nếu không chủ ý.
- Stage: preview xa, black detail, không flicker/chớp mạnh, không che diễn viên, kiểm hold kéo dài, trigger bất ngờ, skip/abort, transition nhiều pha, recovery khi máy phát lỗi. Tổng duyệt với LED thật chưa thực hiện trong lab cũ.
- Mỗi gate ghi `PASS/PARTIAL/FAIL/NOT TESTED`, evidence, blocker, action. `APPROVED_BY_USER` là quyết định riêng. Không dùng từ production-ready cho prototype chưa qua gate cần thiết.

## 8. Cơ chế backup / khôi phục ngữ cảnh (đề xuất áp dụng từ bây giờ)
- Giữ `00_START_HERE.md` + checkpoint ngắn luôn cập nhật; core kit cho chat mới; archive lab lưu offline. Có thể đưa file MD vào Project sources; không giả định chat mới tự đọc được, yêu cầu đọc rõ tên file. Không cần upload archive lớn nếu chưa dùng asset/script.
- Checkpoint sau mỗi gate, sau mỗi nhận xét quan trọng, trước render tốn tài nguyên, sau review và trước chuyển chat. Ghi dữ liệu đã xem, quyết định user, đề xuất chưa duyệt, phiên bản, paths/hash, nguồn, lỗi, bước tiếp theo một việc cụ thể, ràng buộc không tự bật tạo sinh. Lưu file thật mỗi lần; đừng chỉ nói "đã nhớ". Giữ version cũ, không ghi đè master.
- Naming đề xuất: `SC05_RS02_AMBIENT_v001.mp4`, `SC05_RS02_to_RS03_TRANSITION_v001.mp4`, `SC05_CUE_014` (ví dụ minh họa, không phải ID chính thức); branch test `lab_...`; bản approved tag rõ. File tương đối, không phụ thuộc `/mnt/data` sau khi đổi môi trường. 
- Chat mới: đọc file này + `checkpoint/CURRENT_STATE.md`, skill, file scene đang active, QC và source thật cần dùng. Trả một recap ngắn về 1) mục tiêu 2) quyết định đã duyệt 3) gate hiện tại 4) blocker 5) next step; nếu file thiếu thì báo. Không nghiên cứu lại từ 0, không giả đã tải tất cả memory. Brainstorm trước khi chạy tool tạo sinh, tiếp tục đúng gate.
- Ưu tiên xác nhận source đã lưu vào vị trí bền vững (máy người dùng/Drive/GitHub/Project files nếu thích hợp) và kiểm hash. Sandbox link là bản trao đổi, không phải backup vĩnh viễn. Không tự upload external hoặc chia sẻ tài sản người dùng.

## 9. Reading order & files
1. File này (workflow, working agreement, cue system, context recovery).
2. `checkpoint/CURRENT_STATE.md` (trạng thái ngày snapshot, cần cập nhật).
3. `skills/Environment_Layer_Decomposition_SKILL_v0.3.md` (nguyên văn tài liệu kỹ thuật cũ; mục 0 nhắc Mission Control do phương án gộp trước đó — nay không gộp, ưu tiên working agreement này).
4. `skills/ANIMATION_AND_RND.md`, `skills/RESEARCH_INDEX.md` (kế thừa Eden + backlog fluid/atmosphere), `templates/` (scene cards, cue sheet, lab, QC, checkpoint).
5. `legacy/` (mã nguồn và ghi chú thử nghiệm, chưa chạy lại cả pipeline), `tools/` (tiện ích kiểm tra nếu cần). Gói archive lab riêng gồm các version layer, video, source/footage, preview. Không cần đưa tất cả vào context.

**Điểm dừng hiện tại:** chưa nhận master mới; chưa tách, render, generate hay làm thêm R&D sản xuất. Chờ master keys và thông tin sân khấu/scene intent có sẵn để bắt đầu G0/G1. Không yêu cầu người dùng điền lại mọi thứ nếu kịch bản cung cấp rồi.


---

# CURRENT STATE — 2026-12-05 / checkpoint 001
## User decisions (source: current conversation)
- Keep 00_Mission_control and animation lab separate. Do not merge. Mission Control generates/approves master keys; lab studies and builds layer/motion/VFX/video.
- Goal: 30-minute Christmas stage LED system, not AI-generated full 30-minute film. Small scene loops + transitions (very important) + breakpoints timed to actors + event cues as needed.
- Brainstorm before choosing a method. Learn layer separation and motion from internet/professional references; reuse R&D, do not start from zero. No unrequested image/video generation.
- Master keys nearly complete, Eden master changed since lab. Major scene 3 (Incarnation / Nhập Thể) still has image-language issue, as reported by user. No new master keys received in this lab at this checkpoint.
## Evidence carried forward
- Eden v0.1–v0.3 layer skill, three reference sets; old V01, V02, V04, V05, V05.1 archives; Alive, V03, V051, V052 videos and source. User described Eden test as very promising, not an approved final production scene.
- Known bugs/limitations: grayscale-to-RGBA opaque group mattes; V052 pollen fade bug; incomplete occluded geometry, no verified generative inpaint, loop not guaranteed seamless, no actual LED test. See skill and ANIMATION_AND_RND.
- Red Sea old-image brainstorm, no actual layer or motion production. Fluid R&D proposed only.
## Current gate
G0/G1 pending master keys. Workflow v1.0 and backup prepared; new scene list, exact kịch bản, stage dimensions, playback system, budget, final output specs and cue triggers are not yet confirmed in this snapshot. Do not replace script with guesses; retrieve exact source if available.
## Next action
When masters arrive: inventory actual files and versions, inspect each image and map scene roles/continuity across transitions. Propose cue graph and 1–2 representative pilot modules; agree on approach before any production. If source script already supplies information, use it instead of asking again. No new R&D or generation until needed and scoped. 
## Artifact status
`00_START_HERE.md` is current policy for the lab, not a model memory dump. Skill v0.3 is preserved unchanged; earlier Mission Control handoff wording is superseded by decision to keep chats separate. `legacy/` preserves historical code, not generic or rerun. Archive contents and hashes recorded at packaging. No external upload performed. This checkpoint should be updated, versioned and saved by every future successor.

## Verification in this backup
FFmpeg sequential decode and ffprobe count recheck V052: H.264, 1920×1280, 25fps, 16s, 400 frames; no decode error. New read-only QA script also decoded 400 frames. Downsampled seam MAE 0.8775/255 vs adjacent median 0.1105/255 (480px wide); still not seamless-certified. See legacy/V052_seam_recheck.json. No historical render scripts rerun.


---

---
name: environment-layer-decomposition
description: Phân rã ảnh môi trường thành layer RGBA và motion matte cho visual LED, với phục dựng vùng khuất, alpha matting, kiểm định compositing và chuyển động. Dùng cho cảnh mới hoặc chỉnh bộ layer đã có; không tự kích hoạt tạo ảnh/video.
version: 0.3
status: experimental-production-workflow
---

# Environment Layer Decomposition — SKILL v0.3

## 0. Cách dùng trong 00_Mission_control
Đọc toàn bộ tài liệu này trước khi tách cảnh. Đây là bản tổng hợp R&D của Eden, không phải trọng số model, skill đã cài đặt vào ChatGPT hay pipeline tự động dùng được cho mọi ảnh. Khi có file nguồn, mở chính file đó và kiểm tra định dạng/kích thước. Không giả định có thể đọc toàn bộ đoạn chat R&D khác. Giữ master bất biến. Nếu người dùng chỉ yêu cầu brainstorm, không chạy tạo ảnh/video. Nếu người dùng yêu cầu không bật tạo ảnh, không dùng dịch vụ tạo sinh để vẽ lại. Nếu cần công cụ trả phí hoặc thiếu model, báo giới hạn và phân biệt thử nghiệm với kết quả production. Không tự suy diễn quyền dùng asset tham chiếu.

## 1. Mục tiêu và phân biệt thuật ngữ
- Segmentation: xác định vùng pixel nhìn thấy của vật thể; là bước trung gian, không phải bộ layer cuối.
- Decomposition: tái dựng các lớp có nội dung chồng lấp và quan hệ che khuất, để chuyển động độc lập mà không lộ lỗ hoặc kéo vật thể khác theo.
- Visible mask: coverage của vùng quan sát được. Amodal mask: ước lượng cả phần vật thể bị khuất. Reconstruction mask: đánh dấu vùng pixel suy luận/phục dựng. Motion weight: cường độ cho phép biến dạng, không đồng nhất với alpha compositing. Holdout/keepout: vùng bảo vệ hoặc che hiệu ứng; ghi rõ quy ước trắng/đen.
- Clean plate: nền được phục dựng phía sau vật che, phải được nghiệm thu ở phạm vi có thể lộ. Full-frame remove test là kiểm tra bổ sung, không đồng nghĩa mọi vùng cần phục dựng nếu camera tĩnh. Ghi mức độ bất định.
- Tách theo depth + vật liệu + motion + occlusion, không theo số lượng đối tượng hay chia puzzle. Đừng đánh đổi đường biên tự nhiên để đạt một tỷ lệ overlap/alpha tùy ý.

## 2. Bằng chứng từ 3 bộ asset tham chiếu
Xem `references/SKILL_v0.2.md` để đọc phép đo và caveat gốc. 21 PNG nhận được: ArtStation 6, LudicArts Valley 5, Digital Moons Forest 10. ArtStation thiếu layer số 5, filter alpha 0; không tái dựng được project gốc. Valley dùng canvas crop và offset Y; ghép thử MAE 0.3647/255, 98.87% pixel lệch tối đa 5/kênh. Forest dùng alpha mềm, cây-rễ-đất neo cùng nhau, mist và 2 tầng hạt sáng độc lập; ghép Normal Alpha MAE 14.2252/255, không suy diễn được blend/grade gốc. Stress ±24 px: cả Valley và Forest không có lỗ alpha nội vùng trong phép thử, nhưng không chứng minh chất lượng mỹ thuật. Các tỷ lệ alpha và overlap chỉ là bằng chứng cấu trúc, không phải thông số bắt buộc. Không có blind decomposition benchmark hoặc training model đã thực hiện.

## 3. Quy trình trước khi xử lý pixel
1. Mở master và đánh dấu foreground, midground, background, khí quyển, nguồn sáng. Xác định depth và thứ tự che khuất (occlusion graph), cả trường hợp các cành đan nhau.
2. Xác định motion envelope: camera cố định hay parallax, biên độ, góc, độ phân giải đầu ra, tỷ lệ LED nếu biết. Không áp thông số Eden lên cảnh khác. Nếu camera tĩnh, ưu tiên chuyển động nội tại và bảo vệ địa hình; nếu camera chuyển động, cần clean plate/amodal/overscan rộng hơn.
3. Lập layer plan theo nhóm vật liệu: rigid/static, flexible foliage, sky/cloud, water/foam/reflections, light/shadow receivers, FX. Với từng lớp ghi pivot, z-order, vật che trước/sau, cách phục dựng và vùng dự kiến lộ.
4. Làm từng gate nhỏ: A trời/núi/nền xa; B thân-cành-lá; C nước/đá/địa hình; D hoa/cỏ/FX. Mỗi gate xuất preview độc lập, toggle lớp và test displacement trước khi mở rộng.

## 4. Tách và phục dựng
- Seed polygon, GrabCut, màu sắc, mô hình semantic/amodal segmentation nếu thật sự khả dụng chỉ là điểm xuất phát. Dùng trimap FG/BG/unknown và edge-aware alpha matting ở mép. Giữ khe nhỏ giữa cành lá, giảm nhiễm màu nền bằng unmixing/decontamination. Không làm mờ toàn bộ silhouette hoặc xóa mọi component nhỏ: lá/twig nhỏ có thể hợp lệ. Review crop 100% trên nền trắng/đen/xám.
- Nền trời sạch liên tục ở vùng cần lộ; mây có RGB và alpha riêng, không dính màu lá/núi; núi/đường chân trời đứng trước mây. Cloud strip đủ phần đi vào/ra khung, kiểm seam không gian. Không đưa mây procedural vào như thể là mây gốc.
- Tách cấu trúc gỗ khỏi tán lá ở vùng cần chuyển động. Thân/rễ/cành lớn khóa cứng, lá và cành mềm có weight tăng về ngọn, các cụm gần nhau chia sẻ cơn gió. Giữ chân neo cỏ/hoa vào đất. Chỉ animate vùng tin cậy; giảm biên độ tại vùng phục dựng yếu.
- Khôi phục nền và hình học khuất theo occlusion graph; giữ pixel quan sát được, ưu tiên inpainting có mask và kiểm tra vùng ngoài mask nếu công cụ khả dụng. Không gọi nearest-neighbor, diffusion cổ điển, patch synthesis hay mirror padding là generative inpainting/outpainting. Inpainting AI cũng chỉ suy luận nội dung, không thể biết hình học thật từ một ảnh. Nếu không thể phục dựng đẹp, đánh dấu proxy, giới hạn chuyển động; không tự tuyên bố production-ready.
- Suối: giữ cả vùng nước sáng/tối; tách đá nổi, bờ và lòng suối tĩnh khỏi water matte. Tách từng thác; bọt, highlights, mist và reflection độc lập nếu có thể. Tạo flow vectors theo lòng suối, hướng tangent gần đá/bờ, local velocities, eddies; không dịch nguyên khối.
- Ánh sáng: tách receiver masks và sky transmission, không bake FX mới vào composite mặc định. Tách shadow vùng nền khỏi biến dạng hình học. Mist, rays, dust, pollen và leaves là asset/FX tùy chọn ghi rõ độ sâu, occlusion.

## 5. Data contract — bắt buộc
- Master PNG/JPEG bất biến, lưu size và color profile nếu có; layer PNG RGBA straight alpha (hoặc khai báo premultiplied rõ), offset x/y, canvas, bbox, z, pivot, blend, motion envelope. Có thể crop layer để giảm RAM nhưng cần tọa độ chính xác. Overscan ghi offset; mirror padding không phải outpainting thật.
- Motion/visible/reconstruction/holdout mask nên lưu PNG grayscale L, 0..255, white=cho phép hoặc theo quy ước khai báo riêng. Đừng dùng `convert('RGBA')[:,:,3]` để đọc grayscale mask: alpha sẽ thành 255 toàn khung. Nếu mask được lưu RGBA, khai báo channel thật (alpha hay luminance) rồi kiểm tra histogram, vùng nonzero, bbox, union và overlay. Nếu tất cả opaque ngoài dự kiến, fail và sửa trước khi render.
- Không dùng matte grayscale như texture RGB, đọc texture từ master/layer riêng. Đảm bảo mask resize cùng hệ tọa độ với master, flow field rescale vector magnitude khi đổi resolution nếu đơn vị px; kiểm shape/finite values. Không reuse motion matte hay polygon Eden cho cảnh mới.
- Kiểm guard sau khi upsample/blur warp field, bảo vệ pixel đích của thân/đá; cũng kiểm vị trí lấy mẫu không kéo vật thể tĩnh vào texture động. Water keepout cần được áp dụng lên vùng lấy mẫu và vùng đích, có feather thích hợp; warp không gây halo.

## 6. Quality gates — chỉ báo đạt nếu có bằng chứng
| Gate | Kiểm tra |
|---|---|
| I/O | Kích thước, mode, channel, alpha support, bbox, manifest, file tồn tại và load được |
| Static | Composite source-over theo z/blend/offset; MAE, pixel diff, so sánh bằng mắt; không dùng một số đẹp làm chứng minh layer tốt |
| Matte | Solo từng lớp, nền trắng/đen/xám, crop 100%; halo, jaggies, lẫn màu, mất chi tiết nhỏ |
| Occlusion | Tắt occluder; clean plate đủ vùng lộ; phân biệt hole alpha và lỗi hình học/texture |
| Motion | Dịch ± theo envelope; warp theo pivot; trục gió; rigid keepout; test mép và overlap; kiểm không kéo đá/trunk/đất |
| Playback | So sánh frame liên tiếp, kiểm seam thực tế trước/sau mã hóa, decode tất cả frame (không chỉ đọc metadata), preview kích thước gần LED |

Đánh dấu PASS/PARTIAL/FAIL/NOT TESTED. Nếu nền đặc che mọi lỗ, 0% alpha holes không có nghĩa clean plate đẹp. Nếu composite khớp pixel vì giữ ảnh gốc, không có nghĩa đã tách đủ hình học. Đo alpha mass bị che không đồng nhất diện tích hình học. Kiểm cả chuyển động, không chỉ endpoint modulo: render(1)==render(0) chưa chứng minh frame cuối->đầu mượt. Không tuyên bố đã kiểm tra mọi frame nếu chỉ seek vài frame.

## 7. Các bài học thực nghiệm Eden
V01: binary partition, khớp tĩnh nhưng layer không overlap. V02: alpha nhiều mức, local reconstruction, overscan phản chiếu, vẫn dính lá/núi. V04: motion-oriented, 24 lớp, giữ núi/địa hình tĩnh, 5 flow zones, holdout đá. V05: 28 lớp, tách wood/foliage; full removal clean plate còn nhòe và chưa đạt. Generative inpainting chưa được chạy xác minh. V05.1: cleanup specks, group masks; sau đó phát hiện lỗi alpha toàn khung khi convert grayscale. Mask fixes sửa nguồn grayscale; không dùng group RGBA cũ và Stream_Surface_Flowable_RGBA cũ trực tiếp. V05.2: ảnh master làm nền + local mask warp, không phải compositing đủ 28 lớp độc lập. Cải tiến hoa/pollen/bóng, không chứng minh mọi cành lá đã được tách. Mã nguồn V05.2 còn điểm cần sửa: biến `val`/fade của pollen không nhân trực tiếp vào màu overlay, nên opacity khi sinh/tan chưa đúng ý đồ; sửa ở lần reuse, kiểm timing. QC JSON báo 400 frame nhưng đoạn kiểm tra trong chat chỉ seek một số frame, cần decode tuần tự nếu muốn xác nhận toàn bộ.

## 8. Handoff sang animation (tùy cảnh)
- Ưu tiên camera locked-off; cloud trôi một chiều sau cây và núi, không ping-pong. Kết nối texture wrap hoặc phase crossfade cùng chiều; xem seam, không chỉ tin công thức.
- Gió là driver không gian chung: nearby clusters có pha gần nhau, gust lan theo vùng, biên độ theo chiều sâu, lá nhỏ rung nhanh nhẹ, gốc neo. Cây bên phải của Eden cần kiềm chế; không áp toàn bộ tán thành khối cao su.
- Chọn một vài bụi hoa thật có trong cảnh; mỗi bụi một sự kiện rustle ngắn, khác thời điểm; không thêm động vật nếu không được yêu cầu. Hạt pollen có màu gợi màu hoa, tập trung gần nguồn rồi tản dần, alpha birth/death mượt, sáng theo tia nắng, không thành khói dày. Dust thường thưa, khác pollen. Lá rụng thưa, hợp nguồn, depth, occlusion.
- Dòng nước theo 5 vùng Eden (chân thác, khúc trên, khe đá, vùng nông rộng, tiền cảnh) là ví dụ, cảnh khác tự xác định số vùng. Ba thác độc lập. Reflection theo dòng và nguồn sáng.
- Tia nắng mềm, cường độ quét gợi cực quang chứ không thêm cực quang thật. Cùng gust điều khiển dappled shadows, không warp mặt đất. Giảm tối cục bộ ở hai bóng dưới đất và hai góc trên Eden, giữ texture và contrast, tránh flicker/strobe.
- Loop 16s/25fps/400 frames ở bản Eden V05.2 là lựa chọn cụ thể, không bắt buộc cho cảnh mới. Với LED cần xác minh aspect ratio, pixel pitch/playback device và codec nếu được cung cấp. Ưu tiên kiểm motion readability và shadow detail. Không cam kết đã thử trên màn LED khi chưa thử.

## 9. Đóng gói
```
Scene/
  Original.*
  01_Layers/                # RGBA thật
  02_Visible_Masks/         # L hoặc channel khai báo
  03_Reconstruction_Masks/  # vùng đã suy luận
  04_Motion_Mattes/         # weights, holdouts, flow field
  05_Preview/               # contact sheet, composite, solo, toggle, stress
  06_Clean_Plates/
  07_Cloud_Assets/          # khi cần
  08_Optional_FX/
  09_Inpaint_Inputs/        # nếu có proxy cần xử lý tiếp
  manifest.json
  README.md
  QC.json
```
Bàn giao file thật đã kiểm tồn tại; kèm thông số, cách sử dụng, phần proxy, các fail và quyết định tự chọn. Không tạo file/link giả. Không làm video nếu yêu cầu chỉ tách lớp. Khi mở chat mới, dùng tài liệu này làm quy trình và đọc source cụ thể, không cần lặp lại R&D.

## 10. Reference scripts
Trong gói handoff: `scripts/Eden_V04_Decompose.py`, `scripts/Eden_V05_Reconstruct.py`, `scripts/inpaint_local.py`, `scripts/Eden_V051_Render.py`, `scripts/Eden_V052_Render.py`, `scripts/Eden_V051_Seam.py`. Đây là mã thử nghiệm đặc thù Eden, không phải engine generic. V04 cần bộ V02 đầy đủ, V05 cần V04 (xem CLI trong script), render cần giải nén V05.1 đầy đủ và dùng cách đọc matte gốc đã sửa. Các script chưa được chạy lại trong lượt chuyển giao này. Không gọi inpaint_local đã được xác minh. `references/Eden_V051_Mask_Fixes.zip` là bộ sửa mask riêng, không ghi đè archive gốc. Tải bộ Eden V05.1 nếu cần tái tạo cảnh cũ; cảnh mới không cần bộ asset cũ.


---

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