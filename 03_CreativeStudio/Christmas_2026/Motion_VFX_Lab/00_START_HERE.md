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