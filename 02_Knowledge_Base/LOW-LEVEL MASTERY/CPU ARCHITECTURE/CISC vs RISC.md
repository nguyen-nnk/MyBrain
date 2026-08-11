**CISC (Intel/AMD - x86/x86-64)** 
vs 
**RISC (Apple/Qualcomm - ARM/ARM64)**

## 1. Triết lý thiết kế cốt lõi

### CISC (Complex Instruction Set Computer) - Kiến trúc x86

_Đại diện: Intel Core, AMD Ryzen._

- **Triết lý: "Làm nhiều việc nhất có thể trong một câu lệnh."**
    
- **Ví dụ ẩn dụ:** Giống như một chiếc lò vi sóng thông minh. Bạn chỉ cần bấm nút "Nướng Pizza". Bên trong nó sẽ tự rã đông, tự điều chỉnh nhiệt độ, tự canh thời gian.
    
- **Bản chất:** Tập lệnh (Instruction Set) của x86 cực kỳ đồ sộ và phức tạp. Có những lệnh Assembly sinh ra chỉ để làm một nhiệm vụ mã hóa chuyên biệt (như AES-NI).
    
- **Đặc điểm độ dài:** Độ dài của các lệnh Assembly **không cố định (Variable-length)**. Lệnh ngắn nhất có thể chỉ 1 byte (`nop`), lệnh dài nhất có thể lên tới 15 byte.
    
- **Tương tác bộ nhớ:** CISC cho phép một lệnh Assembly thực hiện tính toán _trực tiếp_ trên bộ nhớ (RAM).
    
    - _Ví dụ lệnh x86:_ `add DWORD PTR [rbp-0x4], 1` (Tìm đến vùng RAM của `[rbp-0x4]`, cộng thẳng 1 vào đó).
        

### RISC (Reduced Instruction Set Computer) - Kiến trúc ARM

_Đại diện: Apple M-Series, Snapdragon, Chip điện thoại._

- **Triết lý: "Chia nhỏ mọi thứ thành các lệnh cơ bản, chạy thật nhanh."**
    
- **Ví dụ ẩn dụ:** Giống như một chiếc bếp gas đơn giản. Muốn nướng Pizza, bạn phải tự bật lửa, tự canh lửa nhỏ, tự lật bánh.
    
- **Bản chất:** Tập lệnh của ARM rất nhỏ và cơ bản. Hầu như không có các lệnh "thần thánh" làm nhiều việc cùng lúc.
    
- **Đặc điểm độ dài:** Tất cả các lệnh Assembly (trong chế độ chuẩn) đều có **độ dài cố định (Fixed-length)**, thường là đúng 4 byte (32 bits).
    
- **Tương tác bộ nhớ (Load/Store Architecture):** CPU ARM **TUYỆT ĐỐI KHÔNG** được cộng trừ nhân chia trực tiếp trên RAM. Muốn cộng 1 vào biến trên RAM, nó phải làm 3 bước:
    
    1. `ldr x0, [sp, #16]` (Load: Đem dữ liệu từ RAM lên thanh ghi `x0`)
        
    2. `add x0, x0, #1` (Tính toán trên thanh ghi)
        
    3. `str x0, [sp, #16]` (Store: Ném kết quả từ thanh ghi về lại RAM)
        

## 2. Đường ống lệnh (The Pipeline) & Tốc độ

Tại sao Apple M2 của bạn lại mát và tiết kiệm pin hơn chip Intel? Câu trả lời nằm ở chữ **Fixed-length** (Độ dài lệnh cố định) của ARM.

- **Bên x86 (CISC):** Vì lệnh dài ngắn lộn xộn (từ 1 đến 15 byte), khi CPU x86 "xúc" một vốc mã máy lên, bộ giải mã (Decoder) của nó phải hì hục dò xem lệnh này kết thúc ở đâu, lệnh sau bắt đầu từ đâu. Việc này tiêu tốn rất nhiều silicon, điện năng và tỏa ra nhiều nhiệt.
    
- **Bên ARM (RISC):** Vì mọi lệnh đều dài chính xác 4 byte, CPU ARM chỉ việc chặt mã máy ra thành từng khúc 4 byte bằng nhau tăm tắp và quăng thẳng vào đường ống lệnh (Pipeline). Bộ giải mã của ARM cực kỳ đơn giản gọn nhẹ, chạy cực nhanh và tốn ít điện.
    

> _(Sự thật phũ phàng: CPU Intel/AMD hiện đại bên ngoài là CISC, nhưng bên trong lõi, chúng đã tự động dịch các lệnh x86 cồng kềnh thành các lệnh RISC nhỏ gọi là "micro-ops" để chạy cho nhanh. Chúng đang giả vờ là CISC để giữ tương thích ngược với các phần mềm Windows cũ)._

## 3. Ảnh hưởng trực tiếp đến Reverse Engineering / Pwnable

Đây là lý do bạn bắt buộc phải phân biệt được chúng khi làm CTF:

### Số lượng thanh ghi (Registers)

- **x86-64 (CISC):** Có 16 thanh ghi đa dụng (`rax`, `rbx`, `rcx`, `rdi`, `rsi`...). Vì có ít thanh ghi, x86 rất hay phải dùng Stack để lưu trữ dữ liệu tạm.
    
- **ARM64 (RISC):** Có tới 31 thanh ghi đa dụng (`x0` đến `x30`). Vì có quá nhiều thanh ghi, ARM rất hiếm khi phải đụng xuống Stack, nó tính toán bay lượn trên thanh ghi là đủ.
    

### Quy ước gọi hàm (Calling Convention)

- **x86-64:** Khi hàm A gọi hàm B và truyền 6 tham số, nó sẽ đút 6 tham số đó vào lần lượt 6 thanh ghi: `rdi, rsi, rdx, rcx, r8, r9`. Nếu có tham số thứ 7, nó bị ném xuống Stack.
    
- **ARM64:** Truyền 8 tham số đầu tiên qua các thanh ghi `x0` đến `x7`. Nếu hàm trả về kết quả, kết quả nằm ở `x0`.
    

### Kỹ thuật ROP (Return-Oriented Programming)

Kỹ thuật gom nhặt các mảnh code (Gadgets) để khai thác lỗi:

- **Trên x86:** Vì lệnh dài ngắn không cố định, hacker có thể nhảy vào **giữa** một lệnh Assembly (ví dụ nhảy vào byte thứ 2 của một lệnh dài 4 byte) để CPU dịch sai lệch đi và sinh ra một lệnh Assembly hoàn toàn mới theo ý hacker. (Kỹ thuật Unaligned Instruction).
    
- **Trên ARM:** Không thể làm trò đó! ARM bắt buộc (Aligned) bạn phải nhảy đúng vào ranh giới 4 byte. Điều này khiến việc tìm Gadgets để tấn công trên ARM khó khăn hơn x86 rất nhiều.