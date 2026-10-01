#  FROM C PROGRAM TO PROCESS

## Low-Level Security Foundation

> [!abstract]  
> Mục tiêu Day 1:
> 
> - Xây mental model hoàn chỉnh từ **C source → executable → process**
>     
> - Hiểu sâu **virtual address space**
>     
> - Hiểu chương trình tương tác với OS thông qua **system call**
>     
> - Nối các khái niệm với **Reverse Engineering / Malware / Vulnerability**
>     
> - Thực hiện một mini experiment đầu tiên theo tư duy research
>     
> 
> **Prerequisite đã có:** Command Line, Bash, Computer Network, OS Internal.
> 
> Vì vậy không học lại nhập môn; tập trung vào các mối nối low-level.

---

# 0. Mental Model Của Day 1

Hãy bắt đầu bằng toàn bộ pipeline:

```text
C Source Code
      ↓
Preprocessor
      ↓
Compiler
      ↓
Assembly
      ↓
Assembler
      ↓
Object File
      ↓
Linker
      ↓
Executable
      ↓
Loader
      ↓
Process
      ↓
Virtual Address Space
      ↓
CPU executes instructions
      ↓
System Call
      ↓
Kernel
      ↓
Hardware / OS Resource
```

Điểm quan trọng:

> **Executable trên disk và Process trong RAM không phải là cùng một thứ.**

Executable là **file representation**.

Process là **một execution instance** của program.

---

# 1. Program ≠ Process

## Program

Program là tập hợp instruction và data được lưu dưới một dạng có thể thực thi.

Ví dụ:

```text
hello.c
hello
```

Trong đó `hello` là executable file.

Nó nằm trên storage.

---

## Process

Khi OS tạo một execution context cho program:

```text
Executable
    ↓
OS loads required information
    ↓
Execution context
    ↓
Process
```

Process có:

- Virtual address space
    
- Registers
    
- Program Counter
    
- Stack
    
- Heap
    
- Open files
    
- Security credentials
    
- Process state
    
- Kernel bookkeeping
    

### Mental Model

```text
Program
=
"cái gì cần chạy"

Process
=
"một lần chạy cụ thể của program"
```

Một program có thể tạo nhiều process:

```text
             Program
                │
       ┌────────┼────────┐
       ↓        ↓        ↓
    Process1 Process2 Process3
```

---

# 2. Từ C Source đến Executable

Một chương trình C không nhảy thẳng:

```text
.c → executable
```

Mà về mặt conceptual:

```text
.c
 ↓
Preprocessing
 ↓
Compilation
 ↓
Assembly
 ↓
Object File
 ↓
Linking
 ↓
Executable
```

---

# 3. Preprocessing

Ví dụ:

```c
#include <stdio.h>

#define X 10

int main() {
    printf("%d\n", X);
}
```

Preprocessor xử lý:

- `#include`
    
- `#define`
    
- Conditional compilation
    
- Macro expansion
    

Có thể hình dung:

```text
Source
 ↓
Expand directives
 ↓
Expanded source
```

---

# 4. Compilation

Compiler dịch source code sang representation thấp hơn, thường là assembly hoặc intermediate representation rồi assembly.

```text
C
 ↓
Compiler
 ↓
Assembly
```

Ví dụ ý tưởng:

```c
int add(int a, int b) {
    return a + b;
}
```

có thể trở thành dạng assembly mang tính khái niệm:

```asm
add:
    ...
    add ...
    ...
    ret
```

Assembly phụ thuộc:

- CPU architecture
    
- Compiler
    
- Compiler flags
    
- Optimization level
    

Vì vậy:

> **C source code không quyết định duy nhất binary cuối cùng.**

---

# 5. Assembly → Object File

Assembler biến assembly thành machine code và tạo object file.

```text
Assembly
   ↓
Assembler
   ↓
Object File
```

Object file vẫn có thể chứa:

- Machine instructions
    
- Data
    
- Symbol information
    
- Relocation information
    

Nó chưa nhất thiết là executable hoàn chỉnh.

---

# 6. Linking

Linker kết hợp nhiều object file và library.

```text
main.o
foo.o
libSomething
     │
     ↓
   Linker
     ↓
Executable
```

Ví dụ:

```c
printf(...)
```

`printf` không phải do bạn tự viết trong source.

Nó đến từ library/runtime environment.

Linking giải quyết việc kết nối:

```text
Your Code
   ↕
Library Code
```

---

# 7. Executable

Executable là binary mà OS có thể sử dụng để tạo execution environment.

Trên các hệ điều hành phổ biến, executable có format riêng.

Ví dụ:

```text
Linux  → ELF
macOS  → Mach-O
Windows → PE/COFF
```

### Điều cực kỳ quan trọng

Executable chứa **information để OS biết cách load nó**.

Nó không đơn giản chỉ là:

```text
machine code machine code machine code...
```

Nó còn có metadata phục vụ:

- Loading
    
- Linking
    
- Relocation
    
- Permissions
    
- Sections / segments
    
- Symbols
    
- Debugging
    

Đây sẽ là một phần lớn của Day 2.

---

# 8. Loader

Khi process được tạo và executable cần được thực thi, OS/loader phải đưa những thành phần cần thiết vào execution environment.

Conceptually:

```text
Executable
    ↓
Loader
    ↓
Map code/data
    ↓
Prepare stack
    ↓
Prepare process state
    ↓
Dynamic linking if needed
    ↓
Start execution
```

Ở đây xuất hiện một ý tưởng cực kỳ quan trọng:

> **File trên disk được biến thành một memory image mà CPU có thể thực thi.**

---

# 9. Virtual Address Space

Mỗi process nhìn thấy một address space riêng của nó.

Ví dụ conceptual:

```text
High Address
┌────────────────────┐
│       Stack        │
│        ↓           │
│                    │
│                    │
│        ↑           │
│       Heap         │
├────────────────────┤
│      Libraries     │
├────────────────────┤
│      .bss / Data   │
├────────────────────┤
│      .rodata       │
├────────────────────┤
│      .text         │
└────────────────────┘
Low Address
```

Đây là **virtual address space**, không phải một bản đồ vật lý đơn giản của RAM.

---

# 10. Tại sao cần Virtual Address Space?

Nếu process trực tiếp thao tác với physical RAM thì:

```text
Process A
Process B
Kernel
```

có thể dễ dàng đè lên memory của nhau.

Virtual memory tạo abstraction:

```text
Process A:
0x.... → virtual address

Process B:
0x.... → virtual address
```

Hai process có thể cùng sử dụng một virtual address nhưng ánh xạ tới physical memory khác nhau.

### Mental Model

```text
Process A
Virtual Address
      ↓
   Page Table
      ↓
Physical Memory

Process B
Virtual Address
      ↓
   Page Table
      ↓
Physical Memory khác
```

---

# 11. Các vùng memory quan trọng

Không nên tuyệt đối hóa layout này vì implementation cụ thể phụ thuộc OS, architecture, loader và compiler, nhưng đây là mental model rất hữu ích.

## `.text`

Chứa executable instructions.

```text
.text
→ machine code
```

Thường có quyền:

```text
Read + Execute
```

và thường không cần writable.

Đây là ý tưởng quan trọng đối với **W^X / NX**.

---

## `.rodata`

Read-only data.

Ví dụ:

```c
char *s = "hello";
```

string literal thường được lưu trong vùng read-only data.

---

## `.data`

Initialized writable global/static data.

Ví dụ:

```c
int x = 10;
```

---

## `.bss`

Uninitialized hoặc zero-initialized global/static data.

Ví dụ:

```c
int x;
```

---

## Heap

Memory động:

```c
malloc(...)
new
```

Heap sống theo runtime của process.

---

## Stack

Stack phục vụ:

- Function calls
    
- Local variables
    
- Saved state
    
- Return information
    
- Calling convention
    

Ví dụ:

```c
void foo() {
    int x = 10;
}
```

`x` có thể nằm trên stack tùy compiler và optimization.

### Cực kỳ quan trọng

> Không nên học thuộc “local variable luôn nằm trên stack”.

Compiler có thể:

- Giữ biến trong register
    
- Optimize biến biến mất
    
- Hoist / transform computation
    
- Thay đổi layout
    

Đây là một trong những lý do low-level security phải hiểu **compiler behavior**, chứ không chỉ source code.

---

# 12. CPU thực sự chạy cái gì?

CPU không chạy:

```c
printf("Hello");
```

CPU chạy machine instructions.

Conceptually:

```text
C Source
   ↓
Compiler
   ↓
Machine Code
   ↓
CPU
```

CPU có những trạng thái quan trọng như:

- Registers
    
- Program Counter
    
- Flags
    
- Control state
    

Ví dụ:

```text
RIP / PC
   ↓
"Instruction tiếp theo ở đâu?"
```

Một debugger về bản chất đang giúp ta quan sát/chỉnh sửa execution state này.

---

# 13. User Space vs Kernel Space

Một process bình thường không được tùy ý làm mọi thứ với máy.

Ta có hai conceptual domains:

```text
User Space
──────────────
Application
Libraries
Runtime
──────────────
Kernel Boundary
──────────────
Kernel Space
OS
Drivers
Memory Management
Filesystem
Scheduler
...
```

Process chạy application code chủ yếu ở user mode.

Khi cần một dịch vụ đặc quyền từ kernel:

```text
User Space
     ↓
System Call
     ↓
Kernel
     ↓
Operation
     ↓
Return
     ↓
User Space
```

---

# 14. System Call

System call là cơ chế để user-space program yêu cầu kernel thực hiện những operation thuộc quyền quản lý của kernel.

Ví dụ conceptual:

```text
open file
read file
write file
create process
allocate certain resources
communicate through kernel-managed facilities
```

Không nên nghĩ:

> "syscall = một function bình thường"

Nó là:

> **một controlled transition từ user mode vào kernel mode để yêu cầu dịch vụ của kernel.**

---

# 15. Library Call ≠ System Call

Đây là chỗ rất dễ nhầm.

Ví dụ:

```c
printf(...)
```

không nhất thiết tương đương trực tiếp với một syscall.

Có thể có tầng:

```text
printf()
   ↓
libc / runtime
   ↓
write-like operation
   ↓
syscall
   ↓
kernel
```

Tức là:

```text
Application API
      ≠
System Call Interface
```

Một library function có thể:

- Không cần syscall
    
- Gọi một hoặc nhiều syscall
    
- Làm processing hoàn toàn ở user space
    

---

# 16. System Call Boundary Có Ý Nghĩa Gì?

Boundary này cực kỳ quan trọng trong security.

```text
User-controlled data
        ↓
Application
        ↓
Library
        ↓
Syscall
        ↓
Kernel
```

Mỗi boundary đều đặt ra câu hỏi:

```text
Input có được validate không?

Privilege có được kiểm tra không?

Pointer có hợp lệ không?

Length có được kiểm tra không?

Object có đúng loại không?
```

Đây là lý do vulnerability ở system boundary có thể rất nghiêm trọng.

---

# 17. Từ Process → Syscall

Ví dụ conceptual:

```c
int fd = open("secret.txt", ...);
```

Có thể hình dung:

```text
Your C code
    ↓
Library/API
    ↓
Prepare arguments
    ↓
System call instruction
    ↓
CPU mode transition
    ↓
Kernel
    ↓
Validate request
    ↓
Filesystem operation
    ↓
Return value
    ↓
User process
```

Điều researcher quan tâm có thể là:

> "Ở mỗi bước, data biến đổi như thế nào?"

---

# 18. Security View

Bây giờ nhìn lại toàn bộ pipeline:

```text
Source
 ↓
Compiler
 ↓
Binary
 ↓
Loader
 ↓
Process
 ↓
Memory
 ↓
Execution
 ↓
Syscall
 ↓
Kernel
```

Mỗi tầng tạo ra một attack / analysis surface khác nhau.

---

# 19. Reverse Engineering View

Reverse engineer thường đi ngược:

```text
Binary
 ↓
Disassembly
 ↓
Functions
 ↓
Control Flow
 ↓
Data Flow
 ↓
Behavior
 ↓
Intent
```

Tại sao cần hiểu Day 1?

Vì nếu không hiểu:

```text
Process
Memory
Execution
```

thì reverse dễ trở thành:

> "Nhìn instruction nhưng không biết nó đang đại diện cho cái gì."

---

# 20. Malware Analysis View

Malware analyst có thể quan tâm:

```text
Process Creation
      ↓
Memory Activity
      ↓
File Access
      ↓
Network Activity
      ↓
System Calls
      ↓
Persistence
      ↓
Behavior
```

Vì vậy:

```text
OS knowledge
      ↓
Process knowledge
      ↓
Behavioral analysis
```

là nền tảng rất quan trọng.

---

# 21. Vulnerability View

Một vulnerability có thể xuất hiện ở bất kỳ điểm nào trong pipeline.

Ví dụ:

```text
Input
 ↓
Application
 ↓
Memory
 ↓
Parser
 ↓
Object
 ↓
Syscall / Driver
 ↓
Kernel
```

Có thể gặp các vấn đề như:

```text
Out-of-bounds Access
Use-after-free
Integer Overflow
Improper Validation
Race Condition
Privilege Boundary Error
```

Từ đó hình thành:

```text
Memory
   ↓
Memory Corruption
   ↓
Security Impact
```

---

# 22. Research View

Bây giờ hãy nhìn pipeline không phải như một bài học OS, mà như một **hệ thống có thể nghiên cứu**.

Ví dụ:

```text
Program
  ↓
Compiler
  ↓
Binary
  ↓
Runtime Behavior
```

Ta có thể đặt:

> Compiler optimization có ảnh hưởng thế nào đến khả năng static analysis?

Hoặc:

```text
Source
  ↓
Compiler
  ↓
Binary
  ↓
Reverse
```

Research Question:

> Optimization có làm giảm khả năng recover high-level semantics từ binary không?

Hoặc:

```text
Program
  ↓
Syscall
  ↓
Behavior
```

Research Question:

> Liệu syscall sequence có đủ để phân biệt hai loại behavior?

Đây mới bắt đầu là **research thinking**.

---

# 23. Mini Research Experiment #1

## Research Idea

Không cần AI.

Không cần dataset lớn.

Chỉ cần:

> **Cùng một source code nhưng compiler options khác nhau có làm thay đổi observable binary behavior không?**

---

## Program

Tạo:

```c
#include <stdio.h>

int add(int a, int b) {
    return a + b;
}

int main() {
    int x = 10;
    int y = 20;

    printf("%d\n", add(x, y));

    return 0;
}
```

---

## Experiment

Biên dịch hai phiên bản:

```text
Version A:
-O0

Version B:
-O2
```

Ví dụ trên macOS:

```bash
clang -O0 -o demo_O0 demo.c
clang -O2 -o demo_O2 demo.c
```

---

# 24. Quan sát thứ nhất — File

```bash
file demo_O0
file demo_O2
```

Hỏi:

```text
Hai file có cùng loại executable không?

Architecture có giống không?
```

---

# 25. Quan sát thứ hai — Size

```bash
size demo_O0
size demo_O2
```

Không vội kết luận:

> "O2 luôn nhỏ hơn."

Mục tiêu là:

> Quan sát.

---

# 26. Quan sát thứ ba — Symbol

```bash
nm demo_O0
nm demo_O2
```

So sánh:

```text
Tên symbol
Số lượng symbol
Function visibility
```

Từ đó đặt câu hỏi:

> Compiler optimization làm thay đổi binary representation như thế nào?

---

# 27. Quan sát thứ tư — Assembly

```bash
clang -O0 -S demo.c -o demo_O0.s
clang -O2 -S demo.c -o demo_O2.s
```

So sánh:

```text
demo_O0.s
vs
demo_O2.s
```

Đặc biệt tìm:

```text
add
main
```

### Hỏi:

```text
Function add còn tồn tại như trước không?

Compiler có inline nó không?

Số instruction có thay đổi không?

Stack usage có thay đổi không?

```

---

# 28. Research Insight Đầu Tiên

Từ experiment rất nhỏ này, bạn vừa chạm vào một vấn đề thật:

```text
Source Code
      ↓
Compiler
      ↓
Binary
```

Hai binary có thể:

```text
Same semantics
      ≠
Same representation
```

Điều này cực kỳ quan trọng trong:

- Reverse Engineering
    
- Vulnerability Detection
    
- Malware Analysis
    
- Binary Analysis
    
- Decompilation
    
- Program Analysis
    

---

# 29. Một điều cần nhớ về macOS

Bạn đang dùng macOS.

Vì vậy executable native của macOS thường là:

```text
Mach-O
```

không phải ELF.

Trong các bài low-level tiếp theo, khi học:

```text
ELF Header
Program Header
Section Header
PLT
GOT
```

chúng ta sẽ chủ yếu dùng Linux/ELF để có môi trường thống nhất.

### Mental Model

```text
Executable Concepts
        │
        ├── Linux → ELF
        ├── macOS → Mach-O
        └── Windows → PE
```

Các concept chung vẫn tồn tại:

```text
Code
Data
Symbols
Sections / Segments
Loader Information
Dynamic Linking
```

nhưng format cụ thể khác nhau.

---

# 30. Security Research Question từ Day 1

Chưa cần trả lời.

Chỉ cần bắt đầu suy nghĩ:

### RQ Candidate 1

> How does compiler optimization affect binary-level vulnerability detection?

### RQ Candidate 2

> How does compiler optimization affect reverse engineering accuracy?

### RQ Candidate 3

> Can runtime behavior compensate for information lost during static binary analysis?

### RQ Candidate 4

> Can system-call behavior distinguish two classes of programs that look similar statically?

Chưa cần chọn.

Chúng ta chỉ đang học cách **nhìn thấy research question trong một technical problem**.

---

# 31. Các khái niệm phải phân biệt

## Program

```text
Conceptual executable/software
```

## Executable

```text
Binary representation trên storage
```

## Process

```text
Running instance
```

## Memory

```text
Execution state / data của process
```

## System Call

```text
Controlled interface từ user space vào kernel
```

## Kernel

```text
Privileged OS component quản lý resource và hardware abstraction
```

---

# 32. Common Misconceptions

### ❌ "Program nằm trong RAM thì thành process."

Chưa chính xác.

Process không chỉ là byte của program trong RAM.

Nó là:

```text
Code
+
Memory State
+
CPU State
+
OS-managed State
```

---

### ❌ "Mọi function call đều là syscall."

Sai.

```text
Function call
≠
System call
```

Phần lớn function call thông thường diễn ra trong user space.

---

### ❌ "Mỗi biến local đều nằm trên stack."

Không đảm bảo.

Compiler có thể:

```text
Register allocation
Optimization
Inlining
Elimination
```

---

### ❌ "Binary chính là machine code."

Chưa đủ.

Binary executable còn có metadata cần thiết cho:

```text
Loading
Linking
Relocation
Debugging
Execution
```

---

### ❌ "Memory address trong process chính là physical RAM address."

Sai về mental model.

Process chủ yếu làm việc với:

```text
Virtual Address
```

OS + MMU đảm nhiệm translation.

---

# 33. Day 1 — Research Note

Tạo:

`Research-Observation-01.md`

```markdown
# Research Observation 01

## Observation

Same source code can produce different binaries
under different compiler configurations.

## Experiment

-O0 vs -O2

## Variables

Independent Variable:
Compiler optimization level

Dependent Variables:
- Binary size
- Assembly structure
- Symbols
- Function layout
- Instruction count

## Initial Hypothesis

Compiler optimization changes binary representation
and may affect how easily program behavior can be recovered
from the binary.

## Questions

- Does optimization make reverse engineering harder?
- Does optimization remove useful symbols?
- Does optimization change vulnerability detection?
- Which information remains stable across builds?

## Limitation

Current experiment uses only one small C program.

## Next Question

How does this behavior change when
the program becomes larger or more complex?
```

---

# 34. Obsidian Notes cần tạo hôm nay

```text
10-Low-Level/
├── Program-vs-Process.md
├── Virtual-Address-Space.md
├── Process-Memory-Layout.md
├── User-Space-vs-Kernel-Space.md
└── System-Call.md

30-Research/
├── Research-Question.md
└── Research-Observation-01.md
```

---

# 35. Self-Test — Day 1

Không nhìn note.

### Q1

Từ:

```c
int add(int a, int b) {
    return a + b;
}
```

đến lúc CPU thực thi `add`, hãy mô tả các bước chính.

---

### Q2

Tại sao:

```text
Executable ≠ Process
```

---

### Q3

Process cần virtual address space để làm gì?

---

### Q4

Phân biệt:

```text
Function Call
System Call
```

---

### Q5

Tại sao:

```c
printf(...)
```

không đồng nghĩa trực tiếp với:

```text
syscall
```

---

### Q6

Tại sao cùng một source code có thể sinh ra binary khác nhau?

---

### Q7

Tại sao compiler optimization đặc biệt quan trọng đối với Reverse Engineering?

---

### Q8 — Research Question

Giả sử bạn phát hiện:

```text
-O0 → Binary A
-O2 → Binary B
```

và Reverse Engineer mất nhiều thời gian hơn để phân tích B.

Bạn có thể kết luận:

> "Optimization làm Reverse Engineering khó hơn."

ngay không?

Hãy áp dụng **Day 0 mindset** để trả lời.

---

# 36. Day 1 — Mental Model Cuối Cùng

Nếu phải giữ lại đúng một sơ đồ:

```text
             C PROGRAM
                 │
                 ↓
             COMPILER
                 │
                 ↓
              BINARY
                 │
                 ↓
              LOADER
                 │
                 ↓
              PROCESS
                 │
        ┌────────┼────────┐
        ↓        ↓        ↓
      Memory   CPU     OS State
        │        │        │
        └────────┼────────┘
                 ↓
          User / Kernel
             Boundary
                 │
                 ↓
           SYSTEM CALL
                 │
                 ↓
              KERNEL
                 │
                 ↓
        OS / Hardware Resources
```

Và từ góc nhìn security:

```text
           BINARY
              ↓
         REVERSE ENGINEERING
              ↓
          PROGRAM BEHAVIOR
              ↓
       ┌──────┼──────┐
       ↓      ↓      ↓
   Malware   Vuln   Fuzzing
       │      │      │
       └──────┼──────┘
              ↓
         SECURITY RESEARCH
```

> [!tip]  
> Day 1 không nhằm giúp bạn thuộc “stack, heap, syscall”.
> 
> Mục tiêu là để bạn có thể nhìn một chương trình và hỏi:
> 
> **"Nó đang ở đâu? CPU đang thực thi cái gì? Memory state là gì? Nó đi qua boundary nào? OS nhìn thấy gì? Và từ đó security problem xuất hiện ở đâu?"**
> 
> Khi câu hỏi này trở thành phản xạ, Low-Level Security mới thực sự bắt đầu.