***├── Process Management***
***├── Memory Management***
***├── File System***
***├── Scheduling***
***├── I/O***
***├── Protection***
***└── System Call***


Đó là lúc **OS Internals (Kiến trúc hệ điều hành)** bước ra ánh sáng. OS chính là vị trọng tài, người cấp phát đất đai (bộ nhớ), phân bổ thời gian (CPU) và cung cấp dịch vụ (System Calls) cho các chương trình.

Đối với một Reverse Engineer hoặc System Security Researcher, việc không hiểu OS Internals giống như đi tháo gỡ bom mà không hiểu nguyên lý dòng điện. Dưới đây là 3 trụ cột thiết yếu nhất của OS Internals bạn cần nắm vững:

## 1. Sự chia rẽ quyền lực: User Space và Kernel Space

Kiến trúc máy tính (CPU) có một cơ chế bảo vệ gọi là **Protection Rings** (Các vòng bảo vệ). Hệ điều hành tận dụng cơ chế này để chia thế giới phần mềm thành hai nửa không thể xâm phạm lẫn nhau.

### Kernel Space (Vòng đặc quyền cao nhất - Ring 0)

- **Là ai?** Là lõi trung tâm của hệ điều hành (Kernel).
    
- **Làm gì?** Giao tiếp trực tiếp với phần cứng (RAM, đĩa cứng, card mạng). Nó quản lý toàn bộ tài nguyên của hệ thống.
    
- **Quyền hạn:** Tuyệt đối. Nếu một đoạn code trong Kernel bị lỗi (Bug), hệ thống sẽ gặp thảm họa (Blue Screen of Death trên Windows hoặc Kernel Panic trên Linux/Mac).
    
- **Định hướng Security:** Đây là "chén thánh" của mọi hacker. Nếu khai thác được lỗi ở Kernel, hacker có thể ẩn giấu Rootkit (mã độc tàng hình) sâu đến mức không trình diệt virus nào phát hiện được.
    

### User Space (Vòng quyền hạn thấp - Ring 3)

- **Là ai?** Tất cả mọi phần mềm bạn dùng hàng ngày: Trình duyệt web, iTerm2, game, và cả các file C++ bạn tự biên dịch.
    
- **Làm gì?** Thực thi các logic tính toán thông thường.
    
- **Quyền hạn:** Rất hạn chế. Code ở User Space **KHÔNG BAO GIỜ** được phép chọc trực tiếp vào RAM, không được điều khiển ổ cứng. Nếu một chương trình ở đây bị lỗi (Crash), chỉ có nó chết, hệ thống vẫn an toàn.
    

## 2. Cầu nối sinh tử: System Calls (Lời gọi hệ thống)

Nếu User Space bị cô lập như vậy, làm sao chương trình C++ của bạn có thể in ra màn hình `std::cout` hoặc đọc một file `.txt`?

Nó phải đi qua một cánh cửa duy nhất do Kernel mở sẵn: **System Call (Syscall)**.

**Quá trình thực thi một lệnh in ra màn hình:**

1. **Chương trình yêu cầu:** Mã máy C++ chuẩn bị dữ liệu cần in và gọi một lệnh ngắt (Software Interrupt).
    
2. **CPU chuyển trạng thái (Context Switch):** CPU tạm dừng chương trình, chuyển từ chế độ User Mode sang Kernel Mode.
    
3. **Kernel kiểm duyệt:** Kernel tiếp nhận yêu cầu, kiểm tra xem chương trình này có quyền in ra màn hình không.
    
4. **Thực thi & Trả về:** Nếu hợp lệ, Kernel sẽ ra lệnh cho Card màn hình vẽ chữ lên. Xong việc, Kernel trả CPU về lại User Mode để chương trình tiếp tục chạy dòng lệnh tiếp theo.
    

> **Góc nhìn Reverse:** Các phần mềm phân tích mã độc (Sandbox) không ngồi đọc từng dòng Assembly của file mã độc. Chúng dùng kỹ thuật "câu móc" (Hooking) vào các Syscall. Khi mã độc gọi Syscall để xin cấp bộ nhớ mới hoặc mở kết nối mạng, Sandbox sẽ ghi log lại toàn bộ hành vi đó.

## 3. Nghệ thuật quản lý bộ nhớ: Virtual Memory (Bộ nhớ ảo)

Đây là phép màu vĩ đại nhất của hệ điều hành. Khi bạn chạy hai chương trình C++ giống hệt nhau, cả hai đều nghĩ rằng chúng đang được cấp phát bộ nhớ bắt đầu từ địa chỉ `0x400000`. Nếu chúng cùng ghi dữ liệu vào một địa chỉ RAM, tại sao hệ thống không bị lỗi đụng độ dữ liệu?

Đó là nhờ **Virtual Memory (Bộ nhớ ảo)**.

- **Không gian ảo độc lập:** Mỗi chương trình (Process) khi chạy lên đều được OS ảo hóa cho một vùng nhớ riêng biệt và liên tục, khiến nó tưởng mình là kẻ duy nhất đang sở hữu toàn bộ RAM. (Đây chính là Memory Layout với Stack, Heap, Text, Data mà ta đã bàn).
    
- **Bảng ánh xạ (Page Table):** Đằng sau hậu trường, Kernel duy trì một cuốn sổ cái. Nó sẽ ánh xạ âm thầm các địa chỉ "ảo" của chương trình thành các khối (Page) nằm rải rác trên RAM vật lý thực sự.
    
- **An ninh tối đa:** Chương trình A không thể vô tình (hay cố ý) đọc hoặc ghi dữ liệu sang bộ nhớ của Chương trình B, vì không gian bộ nhớ của chúng bị cách ly hoàn toàn ở cấp độ phần cứng.
    

**Hacker bẻ gãy bộ nhớ ảo như thế nào?** Nếu hệ điều hành cho phép, Hacker sẽ dùng kỹ thuật **Process Injection (Tiêm mã độc)**. Họ gọi các Syscall đặc biệt (như `ptrace` trên Linux/Mac hoặc `WriteProcessMemory` trên Windows) để ép Kernel cho phép ghi mã máy độc hại từ không gian ảo của chương trình A sang không gian ảo của chương trình B (thường là một tiến trình hệ thống như `explorer.exe`).