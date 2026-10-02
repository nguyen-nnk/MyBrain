# B.2.2 — CPU EXECUTION MODEL

## Registers → Program Counter → Instruction → Fetch → Decode → Execute

> [!abstract]  
> Mục tiêu:
> 
> - Hiểu CPU execution model ở mức đủ sâu để đọc Assembly
>     
> - Hiểu Register Set trong lúc CPU thực thi chương trình
>     
> - Hiểu Program Counter / Instruction Pointer
>     
> - Hiểu Instruction thực chất là gì
>     
> - Hiểu Stack Pointer
>     
> - Hiểu Flags
>     
> - Hiểu vòng lặp Fetch → Decode → Execute
>     
> - Chuẩn bị nền cho `mov`, `add`, `cmp`, `jmp`, `call`, `ret`
>     

---

# 1. Câu hỏi trung tâm

Ở Phase B.1, ta đã biết:

```text
C Source
   ↓
Compiler
   ↓
Assembly
   ↓
Machine Code
```

Bây giờ có một câu hỏi mới:

> **Machine code đó được CPU thực thi như thế nào?**

Ví dụ một chương trình cuối cùng có các instruction:

```asm
mov
add
cmp
jmp
ret
```

Ta không muốn chỉ biết:

> "`add` là phép cộng."

Ta muốn biết:

> CPU đang ở trạng thái gì → đọc instruction ở đâu → instruction yêu cầu CPU làm gì → register/memory thay đổi ra sao → CPU biết instruction tiếp theo ở đâu như thế nào?

Toàn bộ bài này xoay quanh câu hỏi đó.

---

# 2. CPU State

Tại một thời điểm, CPU có một trạng thái.

Có thể hình dung đơn giản:

```text
CPU STATE
│
├── Registers
│
├── Program Counter / Instruction Pointer
│
├── Flags / Status
│
└── các trạng thái phần cứng khác
```

Khi CPU thực thi một instruction:

```text
CPU state trước
      ↓
   instruction
      ↓
CPU state sau
```

Ví dụ:

```text
RAX = 10
RBX = 20

add rax, rbx

RAX = 30
RBX = 20
```

Điều thực sự thay đổi là **CPU state**.

Đây là mental model quan trọng nhất để đọc Assembly.

---

# 3. Register là gì?

Register là những vùng lưu trữ rất nhỏ nằm trong CPU, dùng để giữ dữ liệu và trạng thái mà CPU đang cần.

Trên x86-64, các general-purpose registers thường gặp:

```text
RAX
RBX
RCX
RDX
RSI
RDI
R8
R9
R10
R11
R12
R13
R14
R15
```

Chúng có thể chứa:

```text
integer
pointer
address
function argument
temporary value
counter
...
```

Điểm cần nhớ:

> Register chỉ chứa bit pattern. Nó không tự biết bit pattern đó "là integer" hay "là pointer".

---

# 4. Vì sao Register quan trọng?

CPU thực hiện rất nhiều thao tác trên register.

Ví dụ:

```asm
mov rax, 10
mov rbx, 20
add rax, rbx
```

Ta có:

```text
Bước 1:
RAX = 10

Bước 2:
RBX = 20

Bước 3:
RAX = RAX + RBX
     = 30
```

Như vậy Assembly có thể được đọc như một chuỗi biến đổi CPU state:

```text
State 0
 ↓ mov
State 1
 ↓ mov
State 2
 ↓ add
State 3
```

---

# 5. Program Counter / Instruction Pointer

CPU cần biết:

> **Instruction tiếp theo nằm ở đâu?**

Đây là vai trò của **Program Counter (PC)**.

"Program Counter" là tên gọi khái quát của khái niệm này.

Trên x86-64, register tương ứng là:

```text
RIP
```

Trên AArch64, thường gọi là:

```text
PC
```

Do đó:

```text
Program Counter
      ↓
architecture-specific register
      ↓
x86-64 → RIP
ARM64  → PC
```

---

# 6. RIP giữ gì?

Ta có một vùng memory chứa instructions:

```text
Address        Instruction

0x1000         mov rax, 10
0x1007         mov rbx, 20
0x100E         add rax, rbx
0x1011         ret
```

Nếu CPU đang ở instruction đầu:

```text
RIP = 0x1000
```

CPU biết instruction cần được lấy từ vị trí đó.

Sau instruction, execution tiếp tục sang instruction tiếp theo theo quy tắc của instruction hiện tại.

Điểm rất quan trọng:

> **RIP không phải "biến đếm số instruction". Nó biểu diễn vị trí trong instruction stream.**

---

# 7. Tại sao gọi là Instruction Pointer?

Vì nó "trỏ" tới vị trí execution trong code.

Mental model:

```text
                 RIP
                  │
                  ↓
Code Memory:
┌────────────────────────────┐
│ instruction A              │ ← current
│ instruction B              │
│ instruction C              │
│ instruction D              │
└────────────────────────────┘
```

Sau khi A hoàn thành:

```text
                 RIP
                  │
                  ↓
Code Memory:
┌────────────────────────────┐
│ instruction A              │
│ instruction B              │ ← next/current
│ instruction C              │
│ instruction D              │
└────────────────────────────┘
```

Nhưng khi gặp branch:

```asm
jmp 0x2000
```

thì execution không tiếp tục tuần tự nữa.

RIP sẽ được thay đổi để trỏ tới target mới.

---

# 8. Đây là Control Flow

Một chương trình không chỉ chạy:

```text
A
↓
B
↓
C
↓
D
```

Nó có thể:

```text
A
↓
B
↓
if condition
↙        ↘
C         D
↓         ↓
E         F
```

Ở machine level, control flow được thực hiện bằng việc **thay đổi instruction pointer**.

Đó là lý do các instruction như:

```text
jmp
je
jne
jg
jl
call
ret
```

quan trọng.

Chúng tác động tới nơi CPU sẽ tiếp tục thực thi.

---

# 9. Instruction thực chất là gì?

Ở mức machine, instruction là một encoding mà CPU instruction set architecture (ISA) định nghĩa và CPU có thể thực hiện.

Ví dụ:

```text
mov
add
sub
cmp
jmp
call
ret
```

Trong Assembly:

```asm
add rax, rbx
```

là cách con người viết instruction đó.

CPU cuối cùng không đọc chữ:

```text
add
```

CPU đọc **machine-code encoding** tương ứng.

Mental model:

```text
Assembly text
     ↓
Assembler
     ↓
Machine-code bytes
     ↓
CPU
```

---

# 10. ISA là gì?

ISA = **Instruction Set Architecture**.

Đây là "hợp đồng" giữa software và CPU architecture, mô tả những thứ như:

```text
CPU có register nào?
Instruction nào tồn tại?
Instruction nhận operand gì?
Memory access hoạt động thế nào?
Instruction tác động tới flags ra sao?
...
```

Ví dụ:

```text
x86-64
ARM64 / AArch64
```

là hai ISA khác nhau.

Do đó:

```asm
mov rax, rbx
```

là cú pháp/instruction của x86-64.

ARM64 có instruction set và register set khác.

---

# 11. Tại sao cùng C lại ra Assembly khác nhau?

Quay lại:

```c
int add(int a, int b) {
    return a + b;
}
```

Compiler target x86-64:

```text
C
 ↓
IR
 ↓
x86-64 backend
 ↓
x86-64 instructions
```

Compiler target ARM64:

```text
C
 ↓
IR
 ↓
ARM64 backend
 ↓
ARM64 instructions
```

Cùng semantics, nhưng machine representation khác.

Đây chính là thứ bạn đã nhận ra từ B.1.

---

# 12. Stack Pointer

Bây giờ chúng ta đến `RSP`.

CPU cần một vùng memory thường được dùng như **stack** để hỗ trợ:

- function calls
    
- local execution state
    
- lưu tạm dữ liệu
    
- return information
    
- các cơ chế ABI khác
    

Trên x86-64, register thường dùng làm stack pointer là:

```text
RSP
```

Mental model:

```text
        RSP
         ↓
┌──────────────────┐
│ top of stack     │
├──────────────────┤
│ older stack data │
├──────────────────┤
│ ...              │
└──────────────────┘
```

---

# 13. Stack Pointer không phải Stack

Cần phân biệt:

```text
RSP
=
một register

Stack
=
một vùng/cơ chế memory
```

`RSP` giữ một giá trị được dùng để xác định vị trí hiện tại của stack.

Đừng nói:

> "RSP là stack."

Hãy nói:

> "RSP là stack pointer."

---

# 14. Stack hoạt động theo hướng nào?

Trên x86-64 thông thường, stack phát triển về phía **địa chỉ thấp hơn** khi push dữ liệu.

Ví dụ conceptual:

```text
Trước:
RSP = 0x1000

push value

Sau:
RSP = 0x0FF8
```

với một push 8-byte trong trường hợp thích hợp.

Nhưng đừng biến đây thành quy tắc chung cho mọi architecture.

Điểm cần nhớ cho x86-64:

```text
push
→ RSP thay đổi
→ dữ liệu được đặt lên stack
```

---

# 15. Vì sao Stack liên quan tới Function Call?

Giả sử:

```c
int main() {
    foo();
}
```

Execution:

```text
main
 ↓
call foo
 ↓
foo
 ↓
ret
 ↓
main tiếp tục
```

CPU cần lưu thông tin để biết:

> "Sau khi `foo` xong, quay lại đâu?"

Cơ chế `call`/`ret` gắn rất chặt với stack và instruction pointer.

Conceptually:

```text
caller
   │
   │ call
   ↓
stack giữ return information
   │
   ↓
callee
   │
   │ ret
   ↓
quay lại caller
```

Chi tiết ABI/stack frame sẽ được đào sâu ở phần Calling Convention.

---

# 16. Flags là gì?

Một instruction đôi khi không chỉ thay đổi register.

Nó còn cập nhật **flags**, tức các bit trạng thái của CPU.

Trên x86-64, chúng nằm trong:

```text
RFLAGS
```

Ví dụ sau một phép toán/so sánh, CPU có thể lưu thông tin:

```text
kết quả bằng 0?
có carry?
có overflow?
kết quả âm?
...
```

Các thông tin này rất quan trọng cho conditional branch.

---

# 17. Ví dụ: Compare

Giả sử:

```asm
cmp rax, rbx
```

Điều quan trọng là `cmp` giúp CPU xác định mối quan hệ giữa hai giá trị bằng cách cập nhật flags.

Ta có:

```text
RAX
RBX
 ↓
cmp
 ↓
RFLAGS
```

Sau đó instruction như:

```asm
je ...
```

có thể kiểm tra trạng thái thích hợp trong flags để quyết định có nhảy hay không.

---

# 18. Đây là cách `if` của C xuống machine level

C:

```c
if (a == b) {
    foo();
}
```

Conceptually:

```text
load / obtain a
load / obtain b
       ↓
     compare
       ↓
     flags
       ↓
conditional jump
       ↓
foo()
```

Một implementation x86 có thể có dạng:

```asm
cmp ...
jne ...
call foo
```

Không cần nhớ chính xác code hôm nay.

Quan trọng là hiểu:

```text
C condition
   ↓
comparison
   ↓
flags
   ↓
branch
```

Đây là cầu nối cực kỳ quan trọng giữa C và Assembly.

---

# 19. Flags không phải "kết quả phép tính"

Ví dụ:

```asm
cmp rax, rbx
```

không nhất thiết lưu một số nguyên mới vào một register có nghĩa là:

```text
difference = RAX - RBX
```

Theo semantics của `cmp`, CPU cập nhật flags dựa trên phép so sánh tương ứng.

Ta quan tâm tới:

```text
ZF
SF
CF
OF
...
```

Ví dụ:

```text
ZF = 1
```

thường biểu thị kết quả so sánh/operation có tính chất "zero/equal" theo context thích hợp.

---

# 20. Fetch → Decode → Execute

Bây giờ ta có đủ các mảnh để nối lại.

CPU phải thực thi instruction.

Một mental model kinh điển là:

```text
FETCH
  ↓
DECODE
  ↓
EXECUTE
  ↓
REPEAT
```

Đây là **mô hình khái niệm**, không phải mô tả đầy đủ cách CPU hiện đại thực hiện instruction.

---

# 21. FETCH

CPU cần lấy instruction từ instruction stream.

Mental model:

```text
RIP
 ↓
instruction location
 ↓
fetch instruction
```

Ví dụ:

```text
RIP = 0x1000

Memory:
0x1000 → instruction A
```

CPU lấy instruction A.

---

# 22. DECODE

CPU cần hiểu instruction vừa lấy là gì.

Ví dụ machine-code encoding tương ứng với:

```asm
add rax, rbx
```

CPU phải xác định:

```text
operation = ADD
source = RBX
destination = RAX
```

Nói đơn giản:

> Decode biến một chuỗi bit thành cấu trúc operation mà phần thực thi của CPU hiểu được.

---

# 23. EXECUTE

CPU thực hiện operation.

Ví dụ:

```asm
add rax, rbx
```

nếu:

```text
RAX = 10
RBX = 20
```

sau execute:

```text
RAX = 30
RBX = 20
```

Flags cũng có thể thay đổi tùy instruction.

---

# 24. Sau EXECUTE thì sao?

CPU phải tiếp tục execution.

Nếu instruction là instruction tuần tự bình thường:

```text
instruction A
↓
instruction B
```

thì instruction pointer tiến tới vị trí phù hợp của instruction kế tiếp.

Nếu instruction là branch:

```asm
jmp target
```

thì execution chuyển sang target.

Nếu instruction là:

```asm
call foo
```

thì control flow chuyển sang `foo`.

Nếu:

```asm
ret
```

thì control flow quay về nơi caller thích hợp.

Mental model:

```text
Fetch
 ↓
Decode
 ↓
Execute
 ↓
Update CPU state
 ↓
Instruction tiếp theo
 ↓
Fetch
 ↓
...
```

---

# 25. Đây chính là "vòng đời" của execution

Ta có:

```text
                 ┌──────────────┐
                 │              │
                 ↓              │
               FETCH            │
                 ↓              │
               DECODE           │
                 ↓              │
               EXECUTE          │
                 ↓              │
          Update CPU State      │
                 ↓              │
          Update RIP / State    │
                 │              │
                 └──────────────┘
```

Lặp đi lặp lại trong suốt thời gian CPU thực thi instructions.

---

# 26. Nhưng CPU hiện đại có thật sự làm đúng 3 bước tuần tự?

Không đơn giản như vậy.

CPU hiện đại có những kỹ thuật như:

```text
pipelining
superscalar execution
out-of-order execution
speculation
branch prediction
caches
...
```

Nên CPU thực tế có thể xử lý nhiều instruction ở những stage khác nhau cùng lúc.

Ví dụ mental model:

```text
Instruction A → execute
Instruction B → decode
Instruction C → fetch
```

có thể xảy ra theo pipeline.

Tuy nhiên, **Fetch → Decode → Execute vẫn là mental model rất tốt để bắt đầu học ISA và Assembly**.

Không nên nhảy ngay vào microarchitecture.

---

# 27. ISA ≠ Microarchitecture

Đây là một phân biệt quan trọng.

## ISA

Nói:

> CPU "hứa" với software những instruction nào tồn tại và semantics của chúng là gì.

Ví dụ:

```text
x86-64
ARM64
```

## Microarchitecture

Nói:

> Một CPU cụ thể hiện thực ISA đó bên trong như thế nào.

Ví dụ:

```text
pipeline
execution units
branch predictor
cache
out-of-order engine
...
```

Hai CPU có thể cùng hỗ trợ:

```text
x86-64
```

nhưng microarchitecture hoàn toàn khác nhau.

---

# 28. Vì sao chúng ta học ISA trước?

Vì khi đọc Assembly/Reverse, ta chủ yếu cần biết:

```text
Instruction có ý nghĩa gì?
Register nào bị đọc?
Register nào bị ghi?
Memory có được truy cập không?
Flags thay đổi không?
Control flow đi đâu?
```

Chưa cần biết transistor nào thực hiện phép cộng.

Đó là abstraction boundary rất hữu ích.

---

# 29. CPU State qua một ví dụ hoàn chỉnh

Giả sử:

```asm
mov rax, 10
mov rbx, 20
add rax, rbx
```

### State ban đầu

```text
RAX = ?
RBX = ?
RIP = address A
```

### Instruction 1

```asm
mov rax, 10
```

State:

```text
RAX = 10
RBX = ?
RIP = next instruction
```

### Instruction 2

```asm
mov rbx, 20
```

State:

```text
RAX = 10
RBX = 20
RIP = next instruction
```

### Instruction 3

```asm
add rax, rbx
```

State:

```text
RAX = 30
RBX = 20
RIP = next instruction
Flags = updated according to ADD
```

Đây chính là cách đọc Assembly:

> **theo dõi state transformation.**

---

# 30. C → CPU State

Quay lại C:

```c
int x = 10;
int y = 20;
int z = x + y;
```

C nói:

```text
x = 10
y = 20
z = 30
```

Assembly/CPU level hỏi:

```text
x được biểu diễn ở đâu?

y được biểu diễn ở đâu?

CPU lấy chúng từ đâu?

Instruction nào cộng chúng?

Kết quả nằm ở đâu?

Nếu z không cần memory storage thì sao?

```

Đây chính là mental transition:

```text
C semantics
    ↓
Machine state
```

---

# 31. Một điều rất quan trọng: CPU không biết biến `x`

CPU không biết:

```text
x
y
z
```

theo nghĩa tên source-level.

Những tên đó thuộc về source code.

CPU chỉ thấy:

```text
registers
memory
addresses
instructions
control flow
flags
```

Nếu debug information hoặc symbols tồn tại, tools có thể giúp ta liên hệ:

```text
x
↕
machine-level location
```

nhưng bản thân CPU không hiểu khái niệm "biến `x`".

Đây chính là một trong những lý do Reverse Engineering khó.

---

# 32. Liên hệ với Reverse Engineering

Reverse engineer nhận:

```text
Machine code
```

và phải suy luận ngược:

```text
instructions
 ↓
CPU state changes
 ↓
data flow
 ↓
control flow
 ↓
function behavior
 ↓
high-level semantics
```

Ví dụ:

```asm
mov eax, edi
add eax, esi
ret
```

Ta có thể suy luận:

```text
argument 1
argument 2
     ↓
 addition
     ↓
return value
```

và có thể phục hồi một biểu diễn gần với:

```c
return a + b;
```

Nhưng đó là **inference**, không phải CPU thật sự lưu source code C.

---

# 33. Liên hệ với Security

Bây giờ hãy tưởng tượng:

```text
Attacker-controlled data
        ↓
memory
        ↓
register
        ↓
instruction
        ↓
control flow
```

Nếu một bug làm thay đổi:

```text
memory
```

thì nó có thể dẫn đến:

```text
register state
     ↓
control flow
     ↓
program behavior
```

Đó là lý do understanding:

```text
register
memory
RIP
RSP
flags
```

là prerequisite rất mạnh cho vulnerability research.

---

# 34. Một mental model về 4 thứ phải theo dõi

Khi đọc Assembly, hãy luôn hỏi 4 câu:

```text
1. DATA
   Giá trị đang nằm ở đâu?

2. ADDRESS
   Địa chỉ / pointer nào đang được sử dụng?

3. CONTROL
   CPU sẽ đi tới instruction nào tiếp theo?

4. STATE
   Register / flags nào vừa thay đổi?
```

Đây gần như là "bộ kính hiển vi" cho Assembly.

---

# 35. Research Connection

Từ hôm nay, ta có thể hình thành một câu hỏi khá thú vị:

> **Nếu hai compiler tạo ra hai instruction sequence khác nhau nhưng cùng semantics, ta có thể nhận biết rằng chúng đang thực hiện cùng một computation chỉ từ CPU-level behavior không?**

Mental model:

```text
C
 ↓
Compiler A
 ↓
Assembly A
 ↓
CPU behavior
```

và:

```text
C
 ↓
Compiler B
 ↓
Assembly B
 ↓
CPU behavior
```

Hai assembly có thể rất khác:

```text
Assembly A ≠ Assembly B
```

nhưng:

```text
Program behavior ≈ same semantics
```

Đây là một câu hỏi liên quan trực tiếp đến:

```text
Binary Analysis
Reverse Engineering
Program Similarity
Malware Detection
```

Chưa cần giải quyết.

---

# 36. Common Misconceptions

## ❌ CPU chỉ có Register

Không.

CPU tương tác với memory và nhiều thành phần phần cứng khác.

Register chỉ là một phần của CPU state.

---

## ❌ RIP luôn tăng cùng một số cố định

Không.

Instruction có thể có độ dài khác nhau và control-flow instruction có thể thay đổi RIP theo cách khác.

---

## ❌ RSP chính là stack

Không.

RSP là một register dùng để theo dõi stack position.

---

## ❌ Flags là một register chứa "kết quả"

Không hẳn.

Flags là các bit trạng thái được nhiều instruction cập nhật và các instruction khác có thể kiểm tra.

---

## ❌ Fetch → Decode → Execute mô tả đầy đủ CPU hiện đại

Không.

Đó là mental model cơ bản.

CPU hiện đại có pipeline, out-of-order execution, speculation và nhiều cơ chế khác.

---

## ❌ Assembly = CPU state

Không.

Assembly là notation để biểu diễn instructions/low-level operations.

CPU state là trạng thái thực tế của processor khi execute chúng.

---

# 37. Self-Test

### Q1

CPU state gồm những thành phần quan trọng nào mà chúng ta vừa học?

### Q2

Tại sao CPU cần Program Counter / Instruction Pointer?

### Q3

Trên x86-64, Program Counter tương ứng với register nào?

### Q4

Phân biệt:

```text
RSP
Stack
```

### Q5

`RFLAGS` dùng để làm gì?

### Q6

Vì sao `cmp` và conditional jump thường xuất hiện cùng nhau?

### Q7

Hãy mô tả:

```asm
mov rax, 10
mov rbx, 20
add rax, rbx
```

dưới dạng thay đổi CPU state.

### Q8

Tại sao một C variable không đồng nhất với một register?

### Q9

Fetch → Decode → Execute mô tả điều gì?

### Q10 — Reverse

Nếu thấy:

```asm
mov eax, edi
add eax, esi
ret
```

bạn có thể suy luận điều gì ở mức high-level?

Không cần chính xác 100%; hãy giải thích reasoning.

---

# 38. Mental Model Cuối B.2.2

```text
                    PROGRAM
                       │
                       ↓
                  MACHINE CODE
                       │
                       ↓
                     CPU
                       │
             ┌─────────┼─────────┐
             ↓         ↓         ↓
          REGISTERS   MEMORY    FLAGS
             │                    │
             │                    │
             └────────┬───────────┘
                      ↓
                 CPU STATE
                      │
                      ↓
              INSTRUCTION POINTER
                      │
                      ↓
                   FETCH
                      ↓
                   DECODE
                      ↓
                  EXECUTE
                      ↓
               STATE CHANGES
                      │
              ┌───────┴────────┐
              ↓                ↓
       sequential flow      branch/call/ret
              │                │
              └───────┬────────┘
                      ↓
              UPDATE EXECUTION
                      │
                      └────────→ FETCH
```

> [!important]  
> Assembly nên được nhìn như **một chuỗi biến đổi CPU state**.
> 
> Khi đọc một instruction, đừng chỉ hỏi:
> 
> **“Instruction này nghĩa là gì?”**
> 
> Hãy hỏi:
> 
> **“CPU đang có state gì trước instruction này, instruction đọc gì, thay đổi gì, và sau đó execution sẽ đi đâu?”**
> 
> Đây là mental model nền tảng để từ Assembly đi sang **Calling Convention → Stack Frame → Reverse Engineering → Vulnerability Analysis**.