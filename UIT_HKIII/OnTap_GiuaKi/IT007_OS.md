

### P0 — Kiến thức nền cần lấp lỗ hổng

Học để hiểu cơ chế

Chương trình, bộ nhớ và quá trình thực thi

- Source code, compilation, executable và loader.
    
- Program khác process như thế nào.
    
- Địa chỉ bộ nhớ, text/data/heap/stack.
    
- CPU registers, Program Counter (PC) và trạng thái thực thi.
    
- User mode, kernel mode và ý tưởng cơ bản về system call.
    

Mục tiêu không phải học hết kiến trúc CPU hay quản lý bộ nhớ ảo ngay lập tức. Mục tiêu là có đủ nền tảng để hiểu những gì xảy ra khi một chương trình bắt đầu chạy, bị tạm dừng rồi tiếp tục.


### P1 — Process, Thread và CPU Scheduling

Trọng tâm học sâu

Đây là phần tôi muốn bạn dành công sức nhiều nhất, bao gồm:

- Process states, state transitions, PCB và process queues.
    
- Long-term, medium-term và short-term scheduler.
    
- Context switch, dispatcher và chi phí chuyển đổi.
    
- `fork()`, họ hàm `exec()`, tạo và kết thúc process.
    
- IPC: shared memory và message passing.
    
- Thread, concurrency, parallelism và các mô hình multithreading.
    
- Những thuật toán CPU scheduling, cách truy vết và tính các chỉ số.
    

Đây là nơi chúng ta kết nối kiến thức OS với System Programming một cách rõ ràng nhất.


### P2 — Cấu trúc và giao diện hệ điều hành

Hiểu và so sánh

- Thành phần và dịch vụ của OS.
    
- API, system call, system program và mối quan hệ giữa chúng.
    
- Monolithic, layered, microkernel, modules và hybrid.
    
- Hệ thống bảo vệ, quản lý bộ nhớ, file và I/O ở mức tổng quan.
    

Phần này vẫn quan trọng cho đề thi. Tuy nhiên, ban đầu ta sẽ ưu tiên hiểu sơ đồ kiến trúc, vai trò của mỗi thành phần và sự khác biệt giữa các mô hình, thay vì đào quá sâu vào mọi loại kernel.


### P3 — Tổng quan và các phân loại

Nắm vững khái niệm

- Mục tiêu và chức năng của OS.
    
- Đơn chương, đa chương, đa nhiệm.
    
- Hệ thống đa xử lý và hệ thống gom cụm.
    
- Đặc điểm, ưu nhược điểm cơ bản của từng loại.
    

Phần này phù hợp với việc học qua bảng so sánh, câu hỏi phân biệt và giải thích ngắn gọn. Không nên dành thời gian quá lớn ở đây trước khi nắm được process và scheduler.