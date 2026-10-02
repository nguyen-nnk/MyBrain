# DAY 2 — ASSEMBLY FUNDAMENTALS

# 0. Ôn lại Day 1

## 0.1. Câu chuyện hôm qua

Khi viết:

```c
int add(int a, int b) {
    return a + b;
}
```

ta đang ở **cấp độ ngôn ngữ C**.

Compiler không đơn giản biến từng dòng C thành từng dòng Assembly.

Nó đi qua một pipeline đại khái:

```text
C Source
   ↓
Preprocessor
   ↓
Translation Unit
   ↓
Compiler Front-end
   ↓
AST / Semantic Analysis
   ↓
IR
   ↓
Optimization
   ↓
Compiler Back-end
   ↓
Target-specific Assembly / Machine Code
```

Điểm quan trọng:

> **IR là lớp trung gian giúp compiler tách logic chương trình khỏi kiến trúc CPU cụ thể.**

Vì vậy cùng một C program có thể:

```text
                 C
                 ↓
                IR
             ↙     ↘
        x86-64     ARM64
```

---

# 1. Từ đây: CPU thực sự nhìn thấy gì?

CPU không hiểu:

```c
int add(int a, int b)
```

CPU cũng không hiểu:

```c
a + b
```

CPU thực thi **machine instructions**.

Ví dụ conceptual:

```text
load value
+
perform addition
+
put result somewhere
+
continue execution
```

Assembly là cách con người biểu diễn những operation đó dưới dạng dễ đọc hơn machine-code bytes.

Mental model:

```text
C
 ↓
"Ý nghĩa"

Assembly
 ↓
"CPU sẽ làm những operation gì?"

Machine Code
 ↓
"Những operation đó được encode thành bytes thế nào?"
```

---

# 2. Assembly không phải "C viết khó hơn"

Đây là một misconception rất hay gặp.

Ví dụ C:

```c
int c = a + b;
```

Ở C, bạn nói:

> Tôi muốn `c` có giá trị `a + b`.

Ở Assembly, bạn gần như phải chỉ rõ:

> Giá trị nằm ở đâu → lấy nó ra → tính toán → đặt kết quả ở đâu.

Assembly vì vậy gần với **machine model** hơn.

---

# 3. Machine Model

Để đọc Assembly, trước tiên cần có mental model về CPU.

Tạm thời hãy tưởng tượng CPU có:

```text
Registers
Memory
Instruction Pointer
Flags
```

CPU làm:

```text
Instruction Pointer
        ↓
   lấy instruction
        ↓
      execute
        ↓
 cập nhật state
        ↓
 instruction tiếp theo
```

Ta sẽ đào từng thành phần.

---

# 4. Register là gì?

Register là những vùng lưu trữ cực nhỏ nằm ngay trong CPU, được CPU sử dụng để giữ dữ liệu hoặc trạng thái mà nó đang xử lý.

Có thể hình dung:

```text
CPU
┌─────────────────────────────┐
│ Registers                   │
│                             │
│ RAX                         │
│ RBX                         │
│ RCX                         │
│ RDX                         │
│ RIP                         │
│ RSP                         │
│ ...                         │
└─────────────────────────────┘
```

Register không giống RAM.

### RAM

```text
Rất lớn
Truy cập theo address
```

### Register

```text
Rất ít
Nằm trong CPU
Được instruction sử dụng trực tiếp
```

Mental model:

```text
CPU
│
├── Registers  ← đang xử lý
│
└── Memory     ← dữ liệu / code bên ngoài CPU
```

---

# 5. Tại sao CPU cần register?

Ví dụ:

```c
int a = 10;
int b = 20;

int c = a + b;
```

CPU không nhất thiết có thể nói:

> "Cộng trực tiếp hai biến C."

Nó cần một cơ chế kiểu:

```text
đưa a vào nơi CPU đang xử lý
đưa b vào nơi CPU đang xử lý
thực hiện phép cộng
giữ kết quả
```

Registers chính là một trong những nơi đó.

Conceptually:

```text
Memory
  │
  ├── a = 10
  └── b = 20
      ↓
    Registers
      ↓
     ADD
      ↓
   Register
      ↓
      30
```

---

# 6. Register không chỉ chứa số

Một register có thể chứa bit pattern được dùng theo nhiều vai trò.

Ví dụ:

```text
integer
address
pointer
function argument
return value
counter
temporary value
```

Điều quan trọng:

> **Register chỉ chứa bit pattern; ý nghĩa của bit pattern phụ thuộc vào instruction và cách chương trình sử dụng nó.**

Ví dụ cùng một `0x1000` có thể được hiểu như:

```text
integer = 4096
```

hoặc:

```text
address = 0x1000
```

---

# 7. Một register đặc biệt: Instruction Pointer

CPU phải biết:

> "Instruction tiếp theo nằm ở đâu?"

Trên x86-64 register này thường gọi là:

```text
RIP
```

Conceptually:

```text
RIP
 ↓
address of next instruction
```

Ví dụ:

```text
RIP = 0x1000

memory:
0x1000 → instruction A
0x1004 → instruction B
0x1008 → instruction C
```

CPU execute A, rồi chuyển tới instruction tiếp theo.

Đừng học đây là quy tắc máy móc kiểu:

```text
RIP += 4
```

Instruction có thể có độ dài khác nhau.

Mental model đúng là:

> **RIP xác định vị trí instruction hiện tại/tiếp theo theo trạng thái thực thi của CPU.**

---

# 8. Một register cực quan trọng khác: Stack Pointer

Trên x86-64:

```text
RSP
```

RSP thường giữ vị trí hiện tại của stack.

Mental model:

```text
RSP
 ↓
┌───────────────┐
│ stack data    │
├───────────────┤
│ ...           │
└───────────────┘
```

Đừng vội học:

> RSP = stack.

Không.

RSP là **một register chứa một giá trị được dùng làm stack pointer**.

Stack là một vùng memory / cơ chế dữ liệu.

---

# 9. Instruction là gì?

Instruction là một operation mà CPU có thể thực hiện.

Ví dụ trên x86-64:

```asm
mov
add
sub
cmp
jmp
call
ret
```

Ta tạm dịch:

```text
mov → di chuyển / sao chép dữ liệu
add → cộng
sub → trừ
cmp → so sánh
jmp → nhảy
call → gọi function
ret → quay về
```

Nhưng bản dịch tiếng Việt này **chỉ để hình dung**, không phải toàn bộ semantics.

---

# 10. `mov` — instruction đầu tiên

Ví dụ:

```asm
mov rax, rbx
```

Hiểu đơn giản:

```text
rax = rbx
```

Tức là copy value.

```text
RBX
 │
 │ value
 ↓
RAX
```

Đây không nhất thiết có nghĩa:

> "move" theo nghĩa xóa RBX.

Sau instruction:

```text
RBX vẫn giữ value cũ
RAX nhận một bản sao
```

Do đó có thể nghĩ:

```text
mov = copy
```

trong rất nhiều trường hợp.

---

# 11. `add`

Ví dụ:

```asm
add rax, rbx
```

Mental model:

```text
RAX = RAX + RBX
```

Ví dụ:

```text
RAX = 10
RBX = 20
```

sau:

```asm
add rax, rbx
```

thì:

```text
RAX = 30
RBX = 20
```

---

# 12. Assembly không có "variable" giống C

Đây là bước chuyển mental model rất quan trọng.

Trong C:

```c
int x = 10;
```

Bạn nghĩ:

```text
x
```

là một variable.

Trong Assembly, ta thường phải xác định:

```text
10 đang nằm ở đâu?
```

Có thể là:

```text
register
```

hoặc:

```text
memory
```

hoặc có thể compiler tối ưu khiến representation bạn tưởng tượng không còn tồn tại theo cách đó.

Vì vậy:

```text
C variable
    ↓
không nhất thiết
    ↓
một memory location cố định
```

---

# 13. Register Operand vs Memory Operand

Ví dụ:

```asm
mov rax, rbx
```

ta đang thao tác:

```text
register → register
```

Trong khi dạng như:

```asm
mov rax, [rbx]
```

lại có ý tưởng:

```text
address = RBX
load value từ memory[address]
→ RAX
```

Dấu:

```text
[rbx]
```

cực kỳ quan trọng trong x86 assembly.

Mental model:

```text
RBX
 ↓
địa chỉ
 ↓
Memory[RBX]
 ↓
value
 ↓
RAX
```

---

# 14. Vì sao điều này quan trọng?

Quay lại Phase A.

Ta đã có:

```c
int x = 10;
int *p = &x;
```

Phase A:

```text
p
 ↓
address của x
 ↓
x
```

Bây giờ Assembly có thể thể hiện những operation gần với điều đó:

```text
register
 ↓
address
 ↓
memory access
```

Đây chính là lúc:

```text
C pointer
        ↓
Assembly memory operand
```

bắt đầu nối với nhau.

---

# 15. Một ví dụ Cực nhỏ

C:

```c
int add(int a, int b) {
    return a + b;
}
```

Một Assembly x86-64 đơn giản có thể có dạng:

```asm
add:
    lea eax, [rdi + rsi]
    ret
```

Chưa cần quan tâm `lea` sâu.

Chỉ quan sát:

```text
rdi
rsi
 ↓
computation
 ↓
eax
 ↓
ret
```

Điều này gợi ý:

```text
a → register
b → register
result → register
```

---

# 16. Đây là lúc Calling Convention bắt đầu xuất hiện

Bạn chưa cần học ABI đầy đủ.

Chỉ cần nhận ra một câu hỏi:

> **Compiler quyết định `a` nằm ở đâu bằng cách nào?**

Không thể mỗi function tự tiện quyết định một kiểu.

Các chương trình cần một quy ước.

Đó chính là:

# Calling Convention

Ví dụ với x86-64 System V ABI, các integer/pointer argument đầu tiên thường đi qua:

```text
RDI
RSI
RDX
RCX
R8
R9
```

Return value thường ở:

```text
RAX
```

Vì thế trong ví dụ:

```c
int add(int a, int b)
```

ta có thể thấy:

```text
a → RDI
b → RSI
return → RAX/EAX
```

Đây là lý do Assembly bắt đầu trở nên đọc được.

---

# 17. Một chi tiết về `EAX` và `RAX`

Trên x86-64:

```text
RAX
```

là register 64-bit.

```text
EAX
```

là phần thấp 32-bit của RAX.

Có thể hình dung:

```text
RAX
┌────────────────────────────────────────┐
│              64 bits                   │
└────────────────────────────────────────┘
│             EAX                        │
└────────────────┘
```

Điều này sẽ rất hay gặp.

---

# 18. `ret` là gì?

Một function cần quay lại nơi nó được gọi.

Conceptually:

```text
caller
  ↓
call function
  ↓
function executes
  ↓
ret
  ↓
caller continues
```

Về cơ chế cụ thể, `call/ret` liên quan rất chặt tới:

```text
stack
return address
RSP
calling convention
```

Chúng ta sẽ đào sâu hơn sau.

---

# 19. Điều quan trọng hôm nay

Không học:

```text
mov = move
add = add
ret = return
```

rồi thôi.

Hãy học:

```text
Instruction
     ↓
CPU state
     ↓
Register / Memory
     ↓
Program execution
```

Ví dụ:

```asm
mov rax, rbx
```

phải đọc được như:

> "Lấy value hiện đang ở RBX và ghi nó vào RAX."

chứ không phải:

> "À, lệnh mov."

---

# 20. Mini Experiment — C → x86 Assembly

Tạo:

```text
add.c
```

```c
int add(int a, int b) {
    return a + b;
}
```

Trên Mac M2:

```bash
clang -target x86_64-apple-macos -O0 -S add.c -o add_x86.s
```

Mở:

```bash
cat add_x86.s
```

Sau đó **đọc từng instruction**.

Bạn có thể sẽ thấy một function dài hơn ví dụ lý tưởng ở trên vì `-O0` ưu tiên việc dễ debug hơn là tối ưu.

Đừng sợ.

Ta sẽ lấy chính output của máy bạn để đọc.

---

# 21. Experiment tiếp theo

Sau đó:

```bash
clang -target x86_64-apple-macos -O2 -S add.c -o add_x86_O2.s
```

So sánh:

```text
-O0
vs
-O2
```

Tự hỏi:

```text
Function có ngắn hơn không?

Có dùng stack không?

Argument được xử lý thế nào?

Return value nằm đâu?

Compiler có bỏ bớt instruction không?
```

---

# 22. Research Connection

Ta bắt đầu có một câu hỏi rất đẹp:

```text
C source
    ↓
-O0
    ↓
Assembly A

C source
    ↓
-O2
    ↓
Assembly B
```

### Research Question candidate

> **How does compiler optimization change the low-level representation of the same program?**

Sau này mới phát triển thành:

```text
Optimization
     ↓
Binary representation
     ↓
Reverse Engineering
     ↓
Recoverability of program semantics
```

---

# 23. Common Misconceptions

## ❌ Register = variable

Không.

Register là hardware-visible storage.

Compiler có thể dùng register để biểu diễn temporary value, nhưng C variable không đồng nhất với register.

---

## ❌ `mov` xóa source

Không.

Thông thường:

```asm
mov rax, rbx
```

là copy value từ RBX sang RAX.

---

## ❌ `[rbx]` là giá trị RBX

Không.

Mental model:

```text
RBX
 ↓
lấy giá trị RBX làm address
 ↓
memory tại address đó
```

---

## ❌ Assembly instruction luôn tương ứng 1-1 với C statement

Không.

```text
1 C statement
→ nhiều instructions

nhiều C operations
→ có thể bị optimize thành rất ít instructions
```

---

# 24. Self-Test

### Q1

CPU khác RAM ở điểm nào?

### Q2

Register dùng để làm gì?

### Q3

`RIP` có vai trò gì?

### Q4

Phân biệt:

```text
register operand
memory operand
```

### Q5

Với:

```asm
mov rax, rbx
```

sau instruction này, giá trị của `rax` và `rbx` thế nào?

### Q6

Với:

```asm
mov rax, [rbx]
```

hãy giải thích `[rbx]` bằng ngôn ngữ của Phase A.

### Q7

Tại sao cần calling convention?

### Q8

Trong ví dụ x86-64 System V:

```c
int add(int a, int b)
```

`a`, `b` và return value thường nằm ở đâu?

### Q9

Tại sao cùng một C function có thể sinh Assembly khác nhau khi `-O0` và `-O2`?

### Q10 — Research

Ta quan sát:

```text
-O0 → 12 instructions
-O2 → 3 instructions
```

Ta có thể kết luận:

> "`-O2` tốt hơn `-O0`."

không?

Hãy áp dụng mindset Day 0.

---

# 25. Mental Model hôm nay

```text
                    C
                    │
                    ↓
              Compiler / IR
                    │
                    ↓
                 Assembly
                    │
             ┌──────┼──────┐
             ↓      ↓      ↓
          Register Memory  Control Flow
             │      │       │
             └──────┼───────┘
                    ↓
                  CPU
                    │
                    ↓
                Program State
```

Một function:

```text
C:
int add(a, b)
```

có thể trở thành:

```text
a ──→ register
b ──→ register
       ↓
    instruction
       ↓
    result register
       ↓
      ret
```

> [!important]  
> **Assembly không phải một phiên bản C khó đọc hơn.**
> 
> Nó là một representation gần CPU hơn, nơi ta bắt đầu phải quan tâm:
> 
> **data đang ở đâu → CPU thao tác thế nào → kết quả đi đâu → control flow tiếp tục ở đâu.**
> 
> Đây chính là cây cầu từ **C Memory Model của Phase A** sang **CPU Execution và Reverse Engineering**.