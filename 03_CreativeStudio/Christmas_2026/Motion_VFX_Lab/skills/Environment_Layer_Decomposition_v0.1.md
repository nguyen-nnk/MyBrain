---
name: environment-layer-decomposition
description: Phân rã cảnh môi trường thành các lớp RGBA có chiều sâu và chuyển động độc lập cho Visual LED; không dùng phân vùng pixel làm asset cuối.
version: 0.1
status: research-draft
---

# Environment Layer Decomposition

## Evidence / R&D 01
Nguồn: bộ parrallex-2 do người dùng cung cấp (6 PNG 920×920, TIFF 3154×3154, video 190 frame). Thứ tự số là giả thuyết compositing; PNG số 5 chưa có trong tập gửi, số 3filter có alpha toàn 0. TIFF không chứa layer có thể truy cập qua Pillow. Không coi đây là ground truth hoàn chỉnh.

| Layer | Alpha 0 (%) | Alpha 1–254 (%) | Alpha 255 (%) |
|---|---:|---:|---:|
| 1 | 0 | 0 | 100 |
| 2 | 38.78 | 61.22 | 0.00024 |
| 3filter | 100 | 0 | 0 |
| 4 | 12.66 | 87.34 | 0 |
| 6 | 42.70 | 57.26 | 0.03450 |
| 7 | 53.46 | 45.07 | 1.48 |

Overlap support (alpha > 0) trên toàn canvas: 2/4 = 57.30%; 4/6 = 48.14%; 6/7 = 40.93%. Đây là dấu hiệu các lớp có nội dung chồng nhau, không phải mục tiêu phần trăm bắt buộc.
Eden V01: 15 PNG chính, alpha chỉ 0/255, overlap 0%, canvas phủ đủ. Composite tĩnh đúng không chứng minh layer có thể chuyển động.

## Pipeline đề xuất
1. Giữ master bất biến, xác định framing, độ sâu, vật thể và motion groups. Ghi rõ camera motion envelope trước khi quyết định độ rộng clean plate.
2. Tạo occlusion graph và thứ tự chồng lớp theo cảnh, không ép mỗi pixel thuộc đúng một layer cuối. Mask nhãn chỉ là dữ liệu trung gian.
3. Xây dựng nền đặc đầy khung; phục dựng phần bị che ở các lớp sau theo phạm vi có thể lộ khi chuyển động; giữ pixel quan sát được ở mức tối đa. Ghi nguồn pixel tái dựng và độ bất định.
4. Tách các nhóm foliage theo depth và pivot. Tạo trimap foreground/background/unknown rồi refine alpha và decontaminate màu nền cũ; không blur toàn bộ silhouette. Khôi phục phần lá/cành cần thiết phía sau vật thể che khuất.
5. Phân tách khí quyển bằng alpha mềm; mây không mang màu trời thừa khi dịch chuyển. Tách mặt suối, nước đổ, bọt/phản chiếu và đá tĩnh theo motion logic. Giữ ánh sáng tĩnh nếu không thể tách đáng tin cậy; FX tạo mới phải đánh dấu rõ.
6. Xuất PNG RGBA straight alpha cùng canvas và tọa độ; lưu mask nhìn thấy, mask amodal, clean plate, layer manifest (z-order, pivot, transform, alpha convention, blend mode, reconstruction region). Có thể xuất bản overscan riêng với offset.
7. Ghép tĩnh so sánh với master; thử nền xám/đen/trắng kiểm tra halo; solo lớp; tắt từng layer trước kiểm tra nền sau; dịch chuyển theo envelope dự kiến, thử tại biên và vùng che khuất. Đánh giá theo hình ảnh ở 100% và kích thước LED.

## Eden V02 — thứ tự ưu tiên
- Nền trời đầy canvas + mây mềm tách riêng; núi và rừng xa có vùng nối tiếp dưới tán cây.
- Tán cây cổ thụ trái/phải: thân và cành lớn neo tĩnh, nhóm lá nhỏ riêng, không gộp cả khối chuyển động.
- Tán trung cảnh trái/phải: mask tinh, phục dựng sau vùng che, pivot theo gốc/cành.
- Đá/lối đi giữ tĩnh; mặt suối và các thác độc lập, bờ đá dùng holdout matte; phản chiếu và bọt là overlay khi có thể tách.
- Bụi cây/hoa gần camera: giữ chân neo, chuyển động phần ngọn; ưu tiên clean alpha hơn số lớp.

## Acceptance tests (đề xuất, chưa benchmark)
- Không lỗ trống hoặc mép canvas bị lộ trong motion envelope đã thống nhất.
- Không halo, không jagged edges không chủ ý, không mảng nền đi theo lá.
- Layer nền phía sau hoàn chỉnh trong vùng có thể lộ; lớp động độc lập khỏi vật thể tĩnh.
- Tái hợp ảnh tĩnh không làm trôi bố cục hay màu; mọi sai khác có lý do.
- Frame đầu/cuối và đạo hàm chuyển động tương thích nếu cần seamless loop.

## Giới hạn
Chưa phân tích được layer số 5, thiết lập blend/transform trong project Blender, hoặc dữ liệu gốc độ phân giải cao của từng PNG. Chưa có benchmark nhiều cảnh hoặc công cụ matting/inpainting đã xác minh. Đây là tài liệu quy trình v0.1, không phải model được huấn luyện hay skill đã cài đặt.