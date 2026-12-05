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