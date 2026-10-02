
| **Chức năng cốt lõi**            | **MIPS (Bạn đã biết)** | **x86-64 (Thế giới PC)**           | **ARM64 (MacBook M2 của bạn)** |
| -------------------------------- | ---------------------- | ---------------------------------- | ------------------------------ |
| **Lưu giá trị trả về của hàm**   | `$v0`, `$v1`           | `RAX`                              | `X0`                           |
| **Truyền tham số vào hàm**       | `$a0` - `$a3`          | `RDI`, `RSI`, `RDX`, `RCX`...      | `X0` - `X7`                    |
| **Trỏ tới đỉnh Stack**           | `$sp`                  | `RSP` (Stack Pointer)              | `SP`                           |
| **Trỏ tới đáy bối cảnh hàm**     | `$fp`                  | `RBP` (Base Pointer)               | `X29` (FP - Frame Pointer)     |
| **Địa chỉ lệnh tiếp theo**       | `$pc`                  | `RIP` (Instruction Pointer)        | `PC`                           |
| **Địa chỉ quay về khi xong hàm** | `$ra`                  | Nằm trên Stack (lệnh `RET` tự lấy) | `X30` (LR - Link Register)     |

### Các hành động cơ bản (Instructions)

Dù chương trình C++ có phức tạp đến đâu, khi biên dịch xuống mã máy, nó chỉ xoay quanh 3 nhóm hành động chính:

- **Nhóm 1: Di chuyển dữ liệu (Memory ↔ Register)**
    
    - **MIPS:** Tách biệt rõ ràng với `lw` (Load Word - lấy từ RAM) và `sw` (Store Word - ghi ra RAM).
        
    - **ARM64:** Tương tự MIPS, dùng `ldr` (Load Register) và `str` (Store Register).
        
    - **x86-64:** Gom chung vào một lệnh vạn năng là `mov`. Ví dụ: `mov rax, [rbp-8]` (Lấy dữ liệu từ RAM bỏ vào thanh ghi RAX).
        
- **Nhóm 2: Toán học & Logic**
    
    - Cả 3 kiến trúc đều có các lệnh cơ bản: `add`, `sub`, `and`, `or`, `xor`.
        
    - Trong Reverse, bạn sẽ cực kỳ hay gặp lệnh `xor eax, eax` (trên x86) hoặc `eor w0, w0` (trên ARM). Lệnh này dùng phép XOR một thanh ghi với chính nó để gán giá trị về `0` nhanh hơn rất nhiều so với việc gọi lệnh `mov`.
        
- **Nhóm 3: Rẽ nhánh & Vòng lặp (Control Flow)**
    
    - **MIPS:** Dùng `beq` (Branch if equal), `bne` (Branch if not equal), `j` (Jump).
        
    - **x86-64:** Thường đi theo cặp. Lệnh `cmp` (so sánh) đi trước, sau đó là `je` (Jump if equal), `jne` (Jump if not equal), hoặc `jmp` (nhảy vô điều kiện).
        
    - **ARM64:** Dùng `cmp` kết hợp `b.eq` hoặc các lệnh gộp cực nhanh như `cbz` (Compare and Branch if Zero).

### Tư duy "Dịch ngược" (Từ C++ nhìn sang Assembly)

Khi làm Reverse, bạn không ngồi dịch lại từng dòng Assembly ra giấy. Bạn nhìn vào một **mẫu hình (pattern)** Assembly và đoán xem lập trình viên đã viết cấu trúc OOP hoặc C++ gì.

Ví dụ kinh điển về cấu trúc `if-else` khi bị "làm phẳng" thành Assembly sẽ có hình hài thế này:

1. So sánh hai thanh ghi (lệnh `cmp`).
    
2. Nhảy nếu điều kiện đúng/sai (lệnh `je` hoặc `bne`) tới một nhãn (label) ở xa.
    
3. Thực thi khối lệnh ngay bên dưới (nếu không nhảy).
    
4. Nhảy vô điều kiện (lệnh `jmp` hoặc `b`) xuyên qua đoạn code phía dưới để tránh thực thi nhầm khối `else`.
    

Chỉ cần nhận diện được mẫu hình 4 bước này, bạn tự động hiểu đó là một câu lệnh `if-else` mà không cần biết chính xác từng thanh ghi đang cộng trừ thế nào.



