Nhật ký điều tra bảo mật

--***Overview***--
- Tôi là một Huynh trưởng vừa mới join vào team Devs một website quản lý hơn 3000 Thiếu nhi ở Xứ đoàn. Tôi hoàn toàn mù tịt về web development nên chỉ đang trong quá trình mày mò vọc vạch xem website mà tôi đã sử dụng suốt 3 năm qua có những gì.
Trong lúc đang vọc vạch, tôi đã vô tình tìm thấy một điều khá thú vị, có thể dẫn đến lỗ hổng trong việc quản lý dữ liệu.

https://doantnttbinhthuan.com/ aka Gabriel
## 0. First_Step
Tôi tạo một bản mirror của mã nguồn trên GitHub để thuận tiện học tập cùng ChatGPT. Trong quá trình đọc code, mỗi khi gặp một khái niệm chưa hiểu, tôi tìm hiểu khái niệm đó rồi quay lại tiếp tục đọc mã nguồn, mục tiêu đơn giản chỉ là học để hiểu ứng dụng hoạt động như thế nào.

Trong quá trình học, tôi đụng tới được hai khái niệm:

- **Authentication (xác thực):** Hệ thống xác định người dùng là ai.
- **Authorization (phân quyền):** Hệ thống quyết định người dùng được phép thực hiện hành động nào trên tài nguyên nào.
    
Sự khác biệt này dẫn tôi đến câu hỏi đầu tiên khi đọc mã nguồn: nếu một người đã đăng nhập thành công, điều gì bảo đảm họ chỉ truy cập được những dữ liệu mà họ có quyền xem?