---
name: environment-layer-decomposition
description: Phân rã cảnh môi trường thành các lớp RGBA có chiều sâu và chuyển động độc lập cho Visual LED; không dùng phân vùng pixel làm asset cuối.
version: 0.2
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
Chưa phân tích được layer số 5, thiết lập blend/transform trong project Blender, hoặc dữ liệu gốc độ phân giải cao của từng PNG. Chưa có benchmark nhiều cảnh hoặc công cụ matting/inpainting đã xác minh. Đây là tài liệu quy trình v0.2, không phải model được huấn luyện hay skill đã cài đặt.


## Evidence / R&D 02–03 (2026-11-30)
Nguồn: Free Background Valley (LudicArts, Franco Giachetti, help file do người dùng cung cấp); Parallax Forest (Digital Moons, bộ PNG do người dùng cung cấp). Chỉ sử dụng để phân tích quy trình; không kèm asset gốc trong tài liệu. Không suy diễn quyền sử dụng thương mại hoặc huấn luyện model từ file shortcut license.

### Valley — 5 RGBA layers, canvas tham chiếu 2048×1638
Tọa độ x=0, y tìm bằng dò sai số RGB trên mẫu pixel alpha>=250, bỏ vùng đã bị các lớp trước che. Thứ tự 05→01, normal source-over. Y là ước lượng từ thực nghiệm, không phải metadata tác giả.

| File | Kích thước | Y | Alpha 0 / 1–254 / 255 (%) | Alpha mass bị che (%) |
|---|---|---:|---|---:|
| 01 | 2048×433 | 1205 | 63.348 / 4.781 / 31.871 | 0 |
| 02 | 2048×672 | 966 | 15.860 / 1.295 / 82.845 | 26.61 |
| 03 | 2048×492 | 639 | 57.348 / 2.232 / 40.419 | 26.41 |
| 04 | 2048×856 | 456 | 28.250 / 1.327 / 70.422 | 60.38 |
| 05 | 2048×1319 | 0 | 0 / 0.607 / 99.393 | 48.15 |

Normal rebuild: RGB MAE=0.3647/255; 60.82% pixel RGB chính xác, 98.87% pixel sai tối đa 5 mức mỗi kênh; composite alpha phủ kín. Alpha mass bị che = sum(alpha_layer * accumulated_front_alpha)/sum(alpha_layer). Không đồng nhất đại lượng này với tỷ lệ diện tích hình học hoặc mục tiêu bắt buộc.

### Forest — 10 RGBA layers, tất cả 1920×1080
| File | Alpha 0 / 1–254 / 255 (%) | Alpha mass bị che (%) |
|---|---|---:|
| 01 Mist | 40.386 / 59.614 / 0 | 0 |
| 02 Bushes | 89.264 / 4.198 / 6.537 | 40.96 |
| 03 Particles | 99.179 / 0.821 / 0 | 23.33 |
| 04 Forest | 59.633 / 2.444 / 37.923 | 42.89 |
| 05 Particles | 99.313 / 0.687 / 0 | 38.87 |
| 06 Forest | 56.467 / 2.815 / 40.717 | 67.81 |
| 07 Forest | 44.198 / 17.551 / 38.251 | 79.56 |
| 08 Forest | 40.384 / 14.886 / 44.730 | 80.83 |
| 09 Forest | 18.079 / 60.503 / 21.419 | 89.30 |
| 10 Sky | 0 / 0 / 100 | 85.86 |

Normal rebuild 10→01: MAE=14.2252, 26.72% RGB chính xác, 50.57% pixel sai tối đa 5 mức mỗi kênh. Mist dưới Bushes MAE=13.5747; bỏ Mist MAE=18.8071. Không xác định được blend, blur, opacity, grade, transform nguyên bản từ các file này. Alpha mass tính theo thứ tự số giả định, không coi là project tác giả đã xác minh. Quan sát: foreground chi tiết và tối; tầng xa ít texture, nhạt màu; rễ cây gắn cùng mặt đất; sương và hai tầng particles độc lập.

## Revised production rules v0.2
- Layer = nhóm depth + motion + vật liệu; không tách mọi vật thể hoặc ép số layer. Giữ thân cây và phần đất neo nếu không có chuyển động tương đối; foliage động cần layer riêng.
- Chấp nhận cropped RGBA hoặc full-canvas; cropped phải kèm x/y, pivot, kích thước master, z-order. Background đầy khung là mặc định an toàn cho Eden, không phải định luật mọi bộ mẫu (Valley chỉ phủ vùng cần thiết nhưng composite vẫn đặc).
- Dùng trimap/matting và edge decontamination ở vùng cần thiết. Alpha trung gian phải có ý nghĩa vật lý/thị giác; không gaussian blur mask toàn ảnh. Layer opaque phần lớn vẫn hợp lệ: Valley 02 có 82.845% alpha 255.
- Khôi phục vùng che khuất có chủ đích, trong motion envelope và overscan; giữ pixel nhìn thấy. Phần tái dựng là suy luận, không gọi là pixel gốc. Đánh dấu reconstruction mask riêng.
- Tầng khí quyển và FX có thể xen giữa các mặt phẳng. Với Eden: mist đáy thác, highlights mặt nước, tia sáng và bụi sáng phải độc lập; dùng alpha/holdout theo vật liệu và độ sâu. Không sao chép màu hoặc tạo sương quá dày chỉ vì mẫu có.
- Kiểm tra static composite bằng MAE, sai số biên, so sánh trực quan; nếu khác nguồn, xác minh thứ tự/blend/grade trước khi đổ lỗi cho mask. Kiểm tra solo, toggle occluder, nền trắng/đen/xám, shift dương/âm theo envelope, và holes nội vùng vs mép khung. Đánh giá thủ công artefact và anchor; không chỉ dựa vào số pixel.
- Benchmark tiếp theo: dùng composite tham chiếu làm input mù, giữ layer gốc làm đối chứng độc lập; phân tích visible alpha, phần che, MAE sau displacement, độ phủ và lỗi thị giác. Chưa thực hiện phân rã mù hay huấn luyện model; số liệu hiện là phân tích reference và thử ghép lại.

## Eden V02: staged gate
Gate A: trời + núi xa, phục dựng sau tán cây và thử dịch chuyển. Gate B: cây/cành/tán và nền rừng, thử alpha matte trên nhiều nền. Gate C: bờ đá, mặt suối, thác và holdout. Gate D: bụi/hoa và FX. Chỉ mở rộng sang lớp tiếp theo khi lớp hiện tại đạt chất lượng; không xuất một ZIP lớn chỉ để đạt đủ số lượng. Với loop 10 giây, ưu tiên camera gần tĩnh, chuyển động nội tại của thiên nhiên; biên độ thực phải thống nhất ở bước animation.