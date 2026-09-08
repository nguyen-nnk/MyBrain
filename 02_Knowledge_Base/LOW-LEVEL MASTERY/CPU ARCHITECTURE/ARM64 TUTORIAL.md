Qswdefrgthynlop;'[likljhgnbv cxzvp[0-]\=\
 vcbxz## 1. Bản Đồ Thanh Ghi (Registers)

Kiến trúc ARM64 cực kỳ hào phóng, cung cấp cho bạn 31 thanh ghi đa dụng. Đặc tính này giúp nó ít phải thao tác chậm chạp với RAM.

- **Tên gọi:**
    
    - `X0` đến `X30` (Mỗi thanh ghi to 64-bit / 8 byte).
        
    - `W0` đến `W30` (Là nửa dưới 32-bit của chính thanh ghi X tương ứng. Dùng khi thao tác số nguyên nhỏ).
        
- **Chức năng chuyên biệt (Quy ước gọi hàm - ABI):**
    
    - **`X0` - `X7`:** Dùng để chứa các **tham số truyền vào** một hàm. (Khác biệt lớn với x86 thường dùng Stack).
        
    - **`X0`:** Dùng để chứa **giá trị trả về** (`return`) của một hàm.
        
    - **`X8`:** Thường dùng để chỉ địa chỉ trả về của các Struct (Indirect result location).
        
    - **`X9` - `X15`:** Thanh ghi nháp (Caller-saved). Hàm con có thể dùng thoải mái không cần xin phép, gọi hàm xong có thể bị ghi đè mất.
        
    - **`X19` - `X28`:** Thanh ghi an toàn (Callee-saved). Nếu hàm con muốn xài, nó bắt buộc phải cất giá trị cũ xuống Stack trước, chạy xong phải lôi lên trả lại y nguyên.
        
    - **`X29` (Frame Pointer - FP):** Giống `rbp` bên x86. Nó chỉ vào **đáy** của Stack Frame hiện tại.
        
    - **`X30` (Link Register - LR):** Chứa địa chỉ quay về (Return Address). _Đây là thanh ghi quan trọng nhất trong Pwnable._
        
    - **`SP` (Stack Pointer):** Chỉ vào **đỉnh** của Stack hiện tại.
        
    - **`PC` (Program Counter):** Chỉ vào dòng lệnh đang chạy (Giống `rip` bên x86). _Mục tiêu tối thượng của mọi Hacker là ghi đè được số vào đây._
        

## 2. 4 Nhóm Lệnh Cơ Bản Bạn Sẽ Thấy Mỗi Ngày

### A. Di chuyển dữ liệu trên RAM (Load & Store)

Đặc trưng của kiến trúc RISC: Bạn không thể cộng 1 vào 1 biến trên RAM. Phải mang nó lên thanh ghi trước.

- `LDR x0, [x1]` : (Load) Lấy dữ liệu nằm ở địa chỉ bộ nhớ được trỏ bởi `x1`, đưa vào thanh ghi `x0`.
    
- `STR x0, [x1]` : (Store) Lấy dữ liệu đang có trong thanh ghi `x0`, ném thẳng xuống địa chỉ bộ nhớ được trỏ bởi `x1`.
    
- `STP x29, x30, [sp, #-16]!` : (Store Pair) Lưu một lúc 2 thanh ghi xuống Stack. Lệnh này xuất hiện ở 100% các Prologue (đầu hàm) để cất giá trị đáy Stack (`x29`) và địa chỉ quay về (`x30`) xuống Stack. Dấu `!` nghĩa là sau khi cất xong thì cập nhật lại vị trí đỉnh Stack (`sp`).
    

### B. Tính toán số học & Logic

Phép toán trên ARM64 ghi kết quả vào thanh ghi **đầu tiên** bên trái.

- `ADD x0, x1, x2` : Tính `x1 + x2`, ném kết quả vào `x0`.
    
- `SUB x0, x1, #10` : Tính `x1 - 10`, ném kết quả vào `x0`. (Chữ `#` đứng trước để chỉ đây là số thuần túy - số đếm - chứ không phải là địa chỉ).
    
- `LSL x0, x1, #2` : Dịch bit sang trái 2 lần (Tương đương việc nhân `x1` với 4).
    

### C. So sánh và Rẽ nhánh (Lệnh If-Else / Vòng lặp)

Để rẽ nhánh, ARM64 dùng một thanh ghi vô hình gọi là cờ trạng thái (Condition Flags: NZCV - Negative, Zero, Carry, Overflow).

- `CMP w0, #0` : So sánh thanh ghi `w0` với số 0. (Lệnh này thực chất là làm phép trừ `w0 - 0`, không lưu kết quả trừ, mà chỉ bật/tắt các cờ trạng thái NZCV).
    
- `B.EQ nhan_01` : (Branch if Equal) Nếu cờ Zero bằng 1 (tức là 2 giá trị lúc nãy so sánh bằng nhau), nhảy đến dòng code có dán nhãn `nhan_01`. (Tương đương `je` bên x86).
    
- `B.NE nhan_01` : (Branch if Not Equal) Nhảy nếu KHÔNG bằng nhau. (Tương đương `jne`).
    

### D. Gọi hàm & Quay về

- `BL ham_in_chu` : (Branch with Link) Nhảy đến `ham_in_chu`. Chữ **"L"** (Link) cực kỳ quan trọng: Trước khi nhảy, nó lén ghi địa chỉ của lệnh tiếp theo vào thanh ghi `X30` (Link Register). Nhờ vậy lát nữa mới biết đường về.
    
- `RET` : Lệnh kết thúc hàm. Nó tự động nhìn vào thanh ghi `X30`, bốc địa chỉ trong đó ra, và bắt PC (Program Counter) nhảy về đúng chỗ đó.
    

## 3. Demo Đọc Hiểu: Một đoạn mã ARM64 thực tế

Hãy tưởng tượng bạn có đoạn C++ sau:

C++

```
int kiem_tra(int a, int b) {
    if (a == b) {
        return 1;
    }
    return 0;
}
```

Khi ném vào Ghidra, nó sẽ biên dịch ra Assembly ARM64 trông như thế này. Đừng hoảng, hãy đọc bình luận bên phải:

Đoạn mã

```
kiem_tra:
    ; (Hàm bắt đầu, không gọi hàm khác nên không cần lưu X30)
    CMP w0, w1       ; So sánh w0 (chứa biến a) và w1 (chứa biến b)
    B.NE Khac_nhau   ; Nếu a != b, nhảy ngay xuống nhãn 'Khac_nhau'
    
    ; Nếu đoạn code này chạy, nghĩa là a == b
    MOV w0, #1       ; Nạp số 1 vào w0 (w0 là nơi chứa kết quả return)
    B Ket_thuc       ; Nhảy thẳng đến kết thúc (bỏ qua đoạn dưới)

Khac_nhau:
    MOV w0, #0       ; Nạp số 0 vào w0

Ket_thuc:
    RET              ; Hàm kết thúc, nhìn vào X30 quay về nơi gọi nó. 
                     ; Kết quả trả về đã nằm 
```