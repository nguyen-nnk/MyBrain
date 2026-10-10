# InSecLab Atlas — Research Notes

> Một bản đồ nghiên cứu được xây dần từ góc nhìn của người mới học An toàn thông tin.

**Trạng thái:** Đang khởi động lại  
**Ngày cập nhật:** 2026-10-10  
**Phạm vi hiện tại:** Bắt đầu từ một paper đã chọn; mở rộng dần khi có thời gian.

## 1. Ý tưởng cốt lõi

InSecLab Atlas không phải danh sách paper để đọc cho thật nhiều. Đây là một bản đồ tri thức: mỗi paper là một mảnh ghép giúp mình hiểu một vấn đề nghiên cứu, cách người ta xử lý nó, họ dùng bằng chứng nào, còn giới hạn gì và câu hỏi nào có thể nối tiếp.

Về lâu dài, Atlas có thể gom paper theo chủ đề và cho thấy các hướng nghiên cứu liên quan với nhau ra sao. Ở giai đoạn hiện tại, chỉ cần làm tốt một paper trước.

## 2. Câu hỏi trung tâm của Atlas

Với mỗi paper:

1. Paper đang cố giải quyết vấn đề gì?
2. Vì sao vấn đề ấy đáng quan tâm hoặc khó giải quyết?
3. Phương pháp của tác giả hoạt động ở mức khái quát như thế nào?
4. Họ dùng thí nghiệm hoặc bằng chứng nào để hỗ trợ claim?
5. Những gì mình biết chắc, những gì mình mới suy luận, và những gì còn chưa hiểu?
6. Limitation của paper mở ra câu hỏi tiếp theo nào?
7. Paper này liên quan thế nào đến các paper/chủ đề khác?

## 3. Quy tắc viết note

- Viết từ góc nhìn của chính mình khi đang học; không giả vờ là chuyên gia.
- Giải thích khái niệm trước khi ném thuật ngữ vào.
- Tách **thông tin được nguồn xác nhận**, **cách mình hiểu**, và **câu hỏi chưa có lời giải**.
- Không biến claim trong paper thành sự thật phổ quát. Kết quả luôn phải đi kèm bối cảnh, dữ liệu, metric và giới hạn.
- Không cần đọc hết một lượt ngay từ đầu. Có thể bắt đầu bằng abstract/overview, nhưng phải ghi rõ phần nào chưa kiểm chứng trong toàn văn.
- Không đặt chỉ tiêu số lượng paper giả tạo. Một note có suy nghĩ và liên kết tốt hơn nhiều note chỉ tóm tắt.

## 4. Khung đọc ba lượt

### Pass 1 — Câu chuyện

Đọc title, abstract, introduction và conclusion nếu có. Mục tiêu: hiểu vấn đề, lý do nghiên cứu, phương pháp tổng quát và claim chính.

### Pass 2 — Cơ chế

Đọc methodology, architecture, algorithm hoặc các phần mô tả hệ thống. Mục tiêu: hiểu tác giả thật sự làm gì, dữ liệu đi qua những bước nào.

### Pass 3 — Bằng chứng

Đọc experimental setup, dataset, baseline, metric, results, discussion và limitations. Mục tiêu: xem kết quả hỗ trợ claim đến mức nào và còn điều gì chưa được chứng minh.

## 5. Khung chuẩn cho một Paper Note

Mỗi paper note nên có:

- **Thông tin thư mục:** tiêu đề, tác giả, nơi công bố, năm, DOI/link.
- **Problem:** vấn đề tác giả muốn giải quyết.
- **Why difficult:** điều gì làm vấn đề khó.
- **Method:** phương pháp, được giải thích bằng ngôn ngữ của mình.
- **Evidence:** dataset, baseline, metric, thiết kế thí nghiệm và kết quả chính.
- **What I understand:** phần mình có thể tự giải thích lại.
- **What I don't understand yet:** điểm cần đọc thêm hoặc tra kiến thức nền.
- **Limitations / questions:** điều paper chưa giải quyết hoặc chưa có đủ bằng chứng.
- **Connections:** chủ đề/paper khác có liên quan.
- **Sources:** nguồn chính thức để có thể quay lại kiểm tra.

## 6. Atlas lớn dần như thế nào?

**Bây giờ:** chuẩn hóa Paper 01 và cách đọc của mình.

**Khi có thêm thời gian:** chọn Paper 02 dựa trên một kết nối tự nhiên từ Paper 01 — chẳng hạn một kỹ thuật, một limitation hoặc một câu hỏi mới.

**Về sau:** gom các paper theo chủ đề như malware analysis, reverse engineering, program analysis, vulnerability detection, fuzzing, LLM/RAG for security hoặc các hướng khác mà paper thực tế dẫn tới. Đây là các nhóm ứng viên, không phải cam kết phải bao phủ tất cả.

**Mục tiêu dài hạn:** tạo bản đồ Problem → Method → Evidence → Limitation → New Question, để Atlas thể hiện các mối liên hệ thay vì chỉ là một danh sách tóm tắt.

## 7. Điểm xuất phát hiện tại

Paper 01 là:

**Leveraging LLMs to Support Malware Analysis from Structured and Semantic Binary Data**

Paper này kết nối các chủ đề malware analysis, dữ liệu phân tích tĩnh/động, LLM, RAG, Threat Intelligence và MITRE ATT&CK. Thông tin khái quát hiện có dựa trên phần giới thiệu chính thức của InSecLab; những chi tiết về thiết kế thí nghiệm và kết quả cần được kiểm tra trong toàn văn trước khi kết luận sâu hơn.

- [Danh mục paper](03-Papers.md)
- [Atlas — hướng dẫn và bản đồ chủ đề](../04_RESEARCH/INSECLAB_ATLAS/README.md)
- [Paper 01 — note đang phát triển](../04_RESEARCH/INSECLAB_ATLAS/Paper-01_LLM-Malware-Analysis.md)
- [Day 0 — Research Mindset & Paper Reading](Daily_Check/DAY%200%20%E2%80%94%20RESEARCH%20MINDSET%20%26%20PAPER%20READING.md)
