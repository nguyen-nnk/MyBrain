![[Ảnh màn hình 2026-08-11 lúc 14.40.18.png]]


### Hạng mục 1: Ngôn ngữ của Máy (CPU & Assembly)

_Đây là công cụ để bạn "đọc hiểu" kẻ thù._

- [ ] **Kiến trúc x86-64 và ARM64 (MIPS là phụ):** Nắm vững sự khác biệt giữa kiến trúc CISC (Intel) và RISC (Apple Silicon).
    
- [ ] **Tập thanh ghi (Registers):** Thanh ghi đa dụng (General-purpose), thanh ghi đặc biệt (Stack Pointer, Base Pointer, Program Counter/Instruction Pointer).
    
- [ ] **Endianness (Little-Endian vs Big-Endian):** Ôn lại cách dữ liệu bị "lật ngược" khi nằm trong RAM (như bài Gatekeeper).
    
- [ ] **Quy ước gọi hàm (Calling Conventions):** (Rất quan trọng) Hàm C++ truyền tham số vào thanh ghi nào? Ai có trách nhiệm dọn dẹp Stack sau khi hàm chạy xong (Caller hay Callee)? (Tập trung vào `cdecl` và chuẩn của x86-64/ARM64).
    

### Hạng mục 2: Lò mổ Code (The Compilation Pipeline)

_Hiểu quá trình này để biết file nhị phân được "lắp ráp" ra sao._

- [ ] **4 bước của Trình biên dịch (GCC/Clang):** Tiền xử lý (Preprocessing) -> Biên dịch (Compilation) -> Dịch hợp ngữ (Assembly) -> Liên kết (Linking).
    
- [ ] **Định dạng File Thực thi:** Cấu trúc file **ELF** (trên Linux) và **Mach-O** (trên Mac). Đọc hiểu các phân vùng `.text`, `.data`, `.rodata`, `.bss`.
    
- [ ] **Static Linking vs Dynamic Linking:** Hiểu rõ tại sao file dùng Dynamic Linking lại nhỏ hơn, và cách hệ điều hành nạp file `.so` / `.dylib` vào lúc chạy.
    
- [ ] **Application Binary Interface (ABI):** Giao thức giao tiếp ở tầng nhị phân giúp các ngôn ngữ khác nhau (C, Rust, Assembly) nói chuyện được với nhau.
    

### Hạng mục 3: Quản lý Bộ nhớ (Memory Management)

_Chiến trường chính của các cuộc tấn công Pwnable._

- [ ] **Virtual Memory (Bộ nhớ ảo) & Paging:** Cơ chế "cú lừa" của OS để cấp cho mỗi Process một không gian nhớ độc lập, MMU, Page Table, Page Fault.
    
- [ ] **The Stack (Ngăn xếp):** Cơ chế LIFO, Stack Frame, Base Pointer (`rbp`), Stack Pointer (`rsp`), biến cục bộ, **Return Address**. Prologue và Epilogue của hàm.
    
- [ ] **The Heap (Vùng nhớ động):** Cơ chế cấp phát qua `malloc/free` hoặc `new/delete`. Khác biệt cốt lõi giữa Stack (OS tự quản) và Heap (Lập trình viên tự quản).
    
- [ ] **Memory Layout:** Nhắm mắt lại cũng phải vẽ được thứ tự các vùng nhớ của một tiến trình đang chạy: Code -> Data -> Heap (chạy lên) -> khoảng trống -> Stack (chạy xuống).
    

### Hạng mục 4: Đa nhiệm & Quyền lực hệ thống (OS Internals)

_Cách các phần mềm chung sống hòa bình (hoặc cấu xé nhau)._

- [ ] **Process (Tiến trình) vs Thread (Luồng):** Sự khác biệt cốt lõi về chia sẻ tài nguyên.
    
- [ ] **Concurrency (Đồng thời) vs Parallelism (Song song):** Hiểu rõ ảo giác đa nhiệm trên 1 nhân CPU, và sức mạnh thực sự trên Đa nhân CPU.
    
- [ ] **Đồng bộ hóa (Synchronization):** Race Condition xảy ra khi nào? (Khái niệm TOCTOU - Time of Check to Time of Use). Cách bảo vệ bằng Mutex/Locks.
    
- [ ] **User Space vs Kernel Space:** Chế độ đặc quyền (Ring 0 vs Ring 3).
    
- [ ] **System Calls (Lời gọi hệ thống):** Cách chương trình nhờ vả Kernel (đọc file, in màn hình) thông qua ngắt phần mềm (Interrupt).
    

### Hạng mục 5: Kỹ thuật Khai thác & Phòng thủ (Offense & Defense)

_Mảnh ghép thực chiến, định hình các bài CTF sắp tới._

- [ ] **Vulnerability cốt lõi:** Buffer Overflow (Tràn bộ đệm) trên Stack.
    
- [ ] **Mục tiêu tấn công:** Kiểm soát thanh ghi Program Counter (`rip`/`pc`) bằng cách ghi đè Return Address.
    
- [ ] **Các lớp khiên phòng thủ của OS hiện đại (Mitigations):**
    
    - **NX bit / DEP:** Cấm thực thi code trên Stack/Heap.
        
    - **ASLR / KASLR:** Xáo trộn địa chỉ bộ nhớ ngẫu nhiên mỗi lần chạy.
        
    - **Stack Canaries:** Chim hoàng yến bảo vệ Return Address khỏi bị ghi đè.
        
    - **PIE (Position Independent Executable):** Randomize toàn bộ địa chỉ của file thực thi.