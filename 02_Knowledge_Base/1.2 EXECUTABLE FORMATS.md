Đó là nhiệm vụ của **Executable Format (Định dạng file thực thi)**. Nó đóng vai trò như một "bản thiết kế" (Blueprint) chứa toàn bộ cấu trúc của chương trình. Khi bạn biên dịch C++ bằng Zsh, kết quả cuối cùng chính là bản thiết kế này.

Hình ảnh này có hữu ích không?

CóKhông



***Portable Executable (PE Windows)***
DOS Header
PE Header (NT)
Section Table
.text (Code)
.data (Init Data)
.rdata (Read-only)


***Executable & Linkable Format (ELF Linux)***
ELF Header
Program Header Table
.text (Mã máy)
.data (Dữ liệu toàn cục)
.bss (Biến chưa khởi tạo)
Section Header Table


***Mach-O (macOS/iOS)***
Mach Header
Load Commands
__TEXT Segment (Code)
__DATA Segment (Vars)
__LINKEDIT (Dynamic)




## 3 Chân kiềng của thế giới Executable

Dù bạn đang dịch ngược mã độc trên Windows hay soi một app trên máy Mac, mọi định dạng thực thi đều chia sẻ một triết lý thiết kế chung với 3 thành phần cốt lõi:
### 1. Magic Bytes & Header (Chứng minh nhân dân)

Hệ điều hành không nhìn vào đuôi file (`.exe` hay `.app`) để quyết định cách chạy. Nó đọc vài byte đầu tiên (Magic Bytes) để xác nhận định danh.

- **Windows (PE):** Bắt đầu bằng 2 byte `MZ` (đại diện cho chữ ký 4D 5A trong hệ Hex). Nếu bạn mở một file lạ mà thấy `MZ` đứng đầu, đó chắc chắn là file của Windows.
    
- **Linux (ELF):** Bắt đầu bằng 4 byte `0x7F 'E' 'L' 'F'`.
    
- **MacOS (Mach-O):** Nhận diện bằng byte `0xFEEDFACE` (cho 32-bit) hoặc `0xFEEDFACF` (cho 64-bit, tức là máy M2 của bạn).
    

### 2. Sections / Segments (Các phân vùng dữ liệu)

Đây là nơi chứa "thịt" của chương trình. Header sẽ khai báo rõ có bao nhiêu phân vùng, mỗi vùng nằm ở offset (khoảng cách) bao nhiêu trong file và cần nạp vào RAM ở địa chỉ nào.

- **`.text` (hoặc `__TEXT` trên Mac):** Phân vùng chứa mã máy Assembly. Nó chỉ có quyền Đọc (Read) và Thực thi (Execute). Nếu mã độc cố tình tự sửa đổi mã lệnh ở đây trong lúc chạy, hệ điều hành sẽ chặn lại ngay.
    
- **`.data` (hoặc `__DATA`):** Chứa các biến toàn cục (Global Variables) mà bạn đã gán giá trị sẵn trong code C++.
    
- **`.bss` (hoặc `__BSS`):** Chứa các biến toàn cục nhưng chưa được gán giá trị.
    
- **`.rodata` (hoặc `__TEXT, __cstring`):** Chứa dữ liệu chỉ đọc (Read-only data), ví dụ như chuỗi văn bản cố định: `printf("Hello World");`.
    

### 3. Import Table (Danh bạ mượn hàm)

Một chương trình C++ không thể tự biết cách vẽ giao diện hay mở file. Nó phải "vay mượn" các hàm hệ thống do Hệ điều hành cung cấp.

- **Trên Windows (PE):** Gọi là IAT (Import Address Table).
    
- **Trên Linux (ELF):** Gọi là PLT (Procedure Linkage Table) và GOT (Global Offset Table).
    
- **Trên MacOS (Mach-O):** Nằm trong phần Load Commands (`LC_LOAD_DYLIB`).
    

> **Tư duy của Reverse Engineer:** Khi phân tích mã độc, việc đầu tiên cần làm là nhìn vào Import Table. Nếu thấy file gọi thư viện mạng (Socket) và thư viện mã hóa (Cryptography) dù nó chỉ đóng giả là phần mềm Máy tính bỏ túi, bạn biết ngay nó có khả năng là Ransomware hoặc Trojan.

## Thực hành ngay trên Terminal Zsh của bạn

Vì bạn đang dùng MacOS, bạn không cần cài thêm công cụ bên thứ 3 nào để soi cấu trúc Mach-O. Apple đã cung cấp sẵn bộ công cụ tuyệt vời tên là `otool`.

Mở Zsh và thử ngay các lệnh sau với bất kỳ lệnh hệ thống nào (ví dụ lệnh `ls`):

- **Xem Header của file Mach-O:**
    
    Bash
    
    ```
    otool -h /bin/ls
    ```
    
- **Xem file mượn những thư viện hệ thống nào (Import Table):**
    
    Bash
    
    ```
    otool -L /bin/ls
    ```
    
- **Xem trực tiếp mã Assembly của phân vùng `__TEXT`:**
    
    Bash
    
    ```
    otool -tv /bin/ls
    ```
    

Khả năng thấu hiểu cấu trúc file này sẽ giúp bạn dễ dàng đọc các kết quả phân tích trên Ghidra sau này, vì Ghidra cũng chỉ đang đọc Header và vẽ lại cấu trúc đó cho bạn dưới dạng đồ họa mà thôi.

Bạn muốn đi sâu vào thành phần nào của file thực thi?

Cơ chế làm xáo trộn Header (Packing)

Thực hành phân tích code C++ với otool
