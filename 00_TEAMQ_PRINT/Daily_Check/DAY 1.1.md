# DAY 1 — LOW-LEVEL SYSTEMS DEEP DIVE

## 0. Mục tiêu

Không học từng khái niệm độc lập.

Mục tiêu là hiểu được:

> **Một chương trình C từ source code trở thành một process đang thực thi trên CPU, tương tác với kernel, sử dụng virtual memory và system call như thế nào.**

Mental model tổng:

```text
C Source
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
Thread
   ↓
Virtual Address Space
   ↓
CPU Execution
   ↓
Privilege Boundary
   ↓
System Call
   ↓
Kernel
   ↓
Hardware / OS Resources
```

---

# 1. DAY 1 KNOWLEDGE TREE

```text
LOW-LEVEL SYSTEMS
│
├── 01. C Runtime / Execution Model
│
├── 02. C → Executable
│   ├── Preprocessor
│   ├── Compiler
│   ├── Assembly
│   ├── Assembler
│   ├── Object File
│   ├── Linker
│   └── Loader
│
├── 03. CPU Execution Model
│   ├── Registers
│   ├── Program Counter
│   ├── Instruction
│   ├── Stack Pointer
│   ├── Flags
│   └── Fetch → Decode → Execute
│
├── 04. Process
│   ├── Process State
│   ├── PID
│   ├── Address Space
│   ├── Resources
│   └── Process Lifecycle
│
├── 05. Thread
│   ├── Thread vs Process
│   ├── Execution Context
│   ├── Registers
│   ├── Stack
│   └── Shared Address Space
│
├── 06. Virtual Memory
│   ├── Virtual Address
│   ├── Physical Address
│   ├── Page
│   ├── Page Table
│   ├── MMU
│   ├── TLB
│   ├── Protection
│   └── Address Translation
│
├── 07. Memory Model
│   ├── Text
│   ├── Read-only Data
│   ├── Data
│   ├── BSS
│   ├── Heap
│   ├── Stack
│   └── Memory Permissions
│
├── 08. Privilege / Protection
│   ├── User Mode
│   ├── Kernel Mode
│   ├── Protection Boundary
│   ├── Exception
│   ├── Interrupt
│   └── Privileged Instruction
│
├── 09. System Call
│   ├── User-space API
│   ├── Syscall Interface
│   ├── Arguments
│   ├── Entry
│   ├── Kernel Handling
│   └── Return to User Space
│
└── 10. Kernel
    ├── Process Management
    ├── Memory Management
    ├── File System
    ├── Scheduling
    ├── Device Management
    └── Security / Isolation
```

---

# 2. Những phần bạn đã liệt kê

Bạn nói:

```text
OS Internal
C → Executable
Process
Thread
Virtual Memory
Syscall
Introduction to Assembly
```

## Đúng, nhưng cần hiểu vai trò

### OS Internal

Không nên coi đây là một topic ngang hàng với Process hay Syscall.

Nó giống một **lớp nền** bao trùm:

```text
OS Internal
├── Process Management
├── Memory Management
├── File System
├── Scheduling
├── I/O
├── Protection
└── System Call
```

Vì bạn đã học OS Internal rồi, **không cần học lại toàn bộ**.

Ta chỉ kéo những phần có liên quan trực tiếp đến execution.

---

# 3. Phần bạn đang thiếu — CPU Execution Model

Đây là thiếu sót lớn nhất.

Nếu không hiểu CPU thực sự execute instruction như thế nào, đoạn:

```text
Assembly
→ Process
→ Syscall
```

sẽ bị đứt.

Cần một mental model rất cơ bản:

```text
Memory
   ↓
Instruction
   ↓
CPU fetches
   ↓
Decode
   ↓
Execute
   ↓
Update registers / memory
   ↓
Next instruction
```

Các thành phần cần biết:

```text
Program Counter / Instruction Pointer
Stack Pointer
General-purpose Registers
Flags
```

Ví dụ trên x86-64:

```text
RIP
RSP
RBP
RAX
RBX
RCX
RDX
RSI
RDI
...
```

Chưa cần học toàn bộ instruction set.

---

# 4. Phần thứ hai bạn thiếu — ABI / Calling Convention

Đây là **mắt xích cực kỳ quan trọng** giữa:

```text
C
↓
Assembly
↓
Function Call
↓
Stack
↓
Register
```

Ví dụ khi:

```c
int add(int a, int b);
```

được gọi, CPU phải có một convention để biết:

> Argument `a` nằm đâu?  
> `b` nằm đâu?  
> Return value nằm đâu?  
> Stack được quản lý thế nào?  
> Function nào chịu trách nhiệm restore state?

Đó là **calling convention / ABI**.

Ví dụ x86-64 System V ABI thường truyền các argument integer đầu tiên qua:

```text
RDI
RSI
RDX
RCX
R8
R9
```

và return value thường ở:

```text
RAX
```

Đây sẽ là cầu nối trực tiếp tới:

```text
Reverse Engineering
Stack
Function Call
Assembly
Debugger
Buffer Overflow
```

**Mình đánh giá đây là bắt buộc phải có.**

---

# 5. Phần thứ ba bạn thiếu — Linker / Loader

Bạn có `C → Executable`, nhưng đừng biến nó thành:

```text
C
 ↓
Compiler
 ↓
Executable
```

Phải hiểu:

```text
C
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
```

Đặc biệt:

> **Linker và Loader là hai thứ khác nhau.**

### Linker

Giải quyết việc kết hợp các object file/library và tạo executable/shared object phù hợp.

### Loader

Khi execution bắt đầu, chịu trách nhiệm đưa các thành phần cần thiết vào address space và thiết lập môi trường để chương trình chạy.

Đây chính là cửa ngõ đi vào:

```text
ELF
Mach-O
PE
Dynamic Linking
Shared Library
Relocation
```

Nên Day 2 có thể dive sâu hơn.

---

# 6. Phần thứ tư bạn thiếu — Memory Hierarchy

Cái này chưa cần đào quá sâu nhưng phải có mental model:

```text
CPU Registers
    ↓
Cache
    ↓
RAM
    ↓
Storage
```

Tại sao?

Vì khi bạn học:

```text
Memory
Virtual Memory
Process
Executable
```

bạn cần phân biệt:

```text
Virtual Memory
≠
RAM
≠
Storage
```

Đồng thời hiểu:

> Một executable “nằm trên disk” nhưng CPU không trực tiếp execute từ cái file đó theo nghĩa đơn giản.

Loader + memory subsystem tạo execution environment cho process.

---

# 7. Phần thứ năm bạn thiếu — Protection / Privilege

Bạn có Syscall, nhưng cần có:

```text
User Mode
      ↓
Protection Boundary
      ↓
Kernel Mode
```

Vì nếu không hiểu protection boundary thì syscall sẽ trở thành:

> “một API đặc biệt để gọi kernel.”

Chưa đủ.

Ta phải hiểu:

> **Tại sao process không được tùy ý truy cập kernel memory?**

> **CPU dựa vào đâu để phân biệt execution privilege?**

> **Tại sao syscall là một controlled transition?**

Đây là nền cho:

```text
Privilege Escalation
Kernel Security
Memory Isolation
Sandboxing
Exploit
```

---

# 8. Phần thứ sáu bạn thiếu — Exception / Interrupt

Không cần đào sâu ngay.

Nhưng nên biết:

```text
Interrupt
Exception
System Call
```

không phải ba từ đồng nghĩa.

Ở level conceptual:

```text
CPU / Hardware / Software
        ↓
Event
        ↓
CPU changes control flow
        ↓
Handler
```

Syscall có thể được thực hiện thông qua cơ chế architectural dành cho software entry vào kernel.

Exception và interrupt phục vụ các loại event khác.

Điểm này về sau cực kỳ hữu ích khi học:

```text
CPU privilege
Kernel entry
Debugging
Page Fault
Signals
```

---

# 9. Process và Thread: nên học cùng nhau

Đừng học:

```text
Process
↓
xong
Thread
↓
xong
```

Hãy học:

```text
Program
    ↓
Process
    ↓
┌───────────────┐
│ Process       │
│               │
│ Address Space │
│ Resources     │
│               │
│ Thread A      │
│ Thread B      │
│ Thread C      │
└───────────────┘
```

Mental model:

### Process

Container cho:

- Address space
    
- Resources
    
- OS state
    
- Security context
    

### Thread

Execution unit trong process.

Nhiều thread thường:

```text
share:
- address space
- heap
- global data
- opened resources
```

nhưng mỗi thread có execution state riêng, điển hình như:

```text
Registers
Stack
Instruction pointer
```

Điểm này cực quan trọng cho:

```text
Race Condition
Thread Safety
Concurrency Bug
Deadlock
Exploit Reliability
```

---

# 10. Virtual Memory không chỉ là “mỗi process có memory riêng”

Đây là chỗ mình muốn dive deep.

Mental model phải là:

```text
Virtual Address
      ↓
      MMU
      ↓
Page Table
      ↓
Physical Address
      ↓
Physical Memory
```

và:

```text
Virtual Address
      ↓
Protection
      ├── Read?
      ├── Write?
      └── Execute?
```

Tức là virtual memory giải quyết nhiều vấn đề:

```text
Address Translation
Isolation
Protection
Sharing
Memory Management
```

Sau này:

```text
Page Fault
TLB
ASLR
NX
DEP
mmap
```

đều mọc ra từ đây.

---

# 11. Memory Layout nên học sau Virtual Memory

Thứ tự mình muốn:

```text
Virtual Memory
      ↓
Address Space
      ↓
Memory Regions
      ↓
Stack / Heap / Data / Text
```

Không học layout như một hình vẽ cần thuộc lòng.

Hãy hỏi:

> **Tại sao vùng này tồn tại?**

> **Ai tạo nó?**

> **Quyền của nó là gì?**

> **Lúc nào nó xuất hiện?**

> **Nó được map như thế nào?**

---

# 12. Assembly cũng không nên học riêng

Bạn nói:

> “Introduction to Assembly”

Mình muốn sửa cách tiếp cận thành:

# Assembly for Understanding Execution

Không học hàng trăm instruction.

Chỉ cần trước tiên:

```text
Registers
↓
Memory operands
↓
Move
↓
Arithmetic
↓
Compare
↓
Conditional jump
↓
Call
↓
Return
```

rồi:

```text
Function Prologue
Function Body
Function Epilogue
```

và:

```text
Stack
↓
Calling Convention
↓
Function Call
```

Như vậy Assembly lập tức có nghĩa.

---

# 13. Cũng cần thêm một lớp: C Memory Model

Bạn biết C rồi, nhưng low-level security cần nhìn C khác đi.

Phải hiểu sâu:

```text
Object
Pointer
Address
Lifetime
Scope
Stack
Heap
Static Storage
Undefined Behavior
```

Đặc biệt:

```text
Pointer ≠ Object
Pointer ≠ Memory itself
```

và:

> C compiler không đảm bảo “source code intuition” của chúng ta luôn giữ nguyên trong binary.

Cần bắt đầu quen với:

```text
Undefined Behavior
Compiler Optimization
Aliasing
Object Lifetime
```

Đây sẽ là cầu nối cực mạnh sang vulnerability research.

---

# 14. Vì vậy Day 1 thực chất có 4 tầng

## Tầng 1 — Language

```text
C
Pointers
Memory
Functions
Objects
```

↓

## Tầng 2 — Compilation

```text
Compiler
Assembly
Object File
Linker
Loader
Executable
```

↓

## Tầng 3 — Execution

```text
CPU
Registers
Calling Convention
Process
Thread
Virtual Memory
```

↓

## Tầng 4 — OS Boundary

```text
User Mode
    ↓
Syscall
    ↓
Kernel
    ↓
Resources
```

Đây mới là Day 1 hoàn chỉnh.

---

# 15. Một điểm cực kỳ quan trọng: đừng học theo thứ tự textbook

Nếu theo textbook:

```text
C
→ Assembly
→ OS
→ Process
→ Memory
→ Syscall
```

rất dễ thấy mỗi chương là một thế giới.

Ta sẽ học theo **causal chain**:

```text
Tôi viết:

int x = 10;

↓

Compiler phải làm gì?

↓

Binary chứa gì?

↓

Loader làm gì?

↓

Process có address space ra sao?

↓

x nằm/được biểu diễn thế nào?

↓

CPU truy cập x thế nào?

↓

Nếu cần kernel thì chuyện gì xảy ra?

↓

Nếu input phá vỡ assumption này thì
security problem xuất hiện ở đâu?
```

Đây là cách mình muốn bạn học Low-Level.

---

# 16. FINAL DAY 1 MAP

```text
                         C
                         │
                         ↓
                  C MEMORY MODEL
                         │
                         ↓
                      COMPILER
                         │
              ┌──────────┴──────────┐
              ↓                     ↓
          Assembly              Object File
              │                     │
              ↓                     ↓
       Calling Convention         Linker
              │                     │
              └──────────┬──────────┘
                         ↓
                    Executable
                         │
                         ↓
                       Loader
                         │
                         ↓
                      Process
                         │
             ┌───────────┴───────────┐
             ↓                       ↓
          Threads               Address Space
             │                       │
             │                ┌──────┴──────┐
             │                ↓             ↓
             │             Virtual       Memory
             │             Memory
             │                │
             │                ↓
             │              MMU
             │                │
             └──────────┬─────┘
                        ↓
                       CPU
                        │
                        ↓
                 User / Kernel
                    Boundary
                        │
                        ↓
                    Syscall
                        │
                        ↓
                     Kernel
                        │
              ┌─────────┼─────────┐
              ↓         ↓         ↓
          Scheduler   Memory    Filesystem
```

---

# 17. Security Connection

Toàn bộ cây trên cuối cùng hội tụ vào:

```text
                    LOW-LEVEL
                       │
        ┌──────────────┼──────────────┐
        ↓              ↓              ↓
      Reverse        Malware       Vulnerability
        │              │              │
        └──────────────┼──────────────┘
                       ↓
                Program Analysis
                       │
                       ↓
                Security Research
```

---

# 18. Thứ tự Dive Deep mình đề xuất

Không cần nhồi tất cả cùng lúc.

### Phase A — C → Binary

```text
C Memory Model
      ↓
Compilation
      ↓
Assembly Basics
      ↓
Object File
      ↓
Linking
      ↓
Executable
```

### Phase B — Binary → Execution

```text
Loader
  ↓
Process
  ↓
Thread
  ↓
CPU Execution
  ↓
Calling Convention
```

### Phase C — Execution → Memory

```text
Virtual Address
      ↓
Page
      ↓
Page Table
      ↓
MMU
      ↓
TLB
      ↓
Protection
```

### Phase D — Execution → Kernel

```text
User Mode
   ↓
Syscall
   ↓
Kernel Entry
   ↓
Kernel Handling
   ↓
Return to User
```

### Phase E — Security

```text
Memory
  ↓
Binary
  ↓
Execution
  ↓
Boundary
  ↓
Vulnerability
```

---

# 19. Definition of "Hiểu sâu"

Với Day 1, mình **không chấp nhận** mức:

> “Process là chương trình đang chạy.”

Mà phải tiến tới:

> “Tôi có thể lấy một chương trình C nhỏ, mô tả nó được compile/link thành executable thế nào, loader tạo process ra sao, address space được hình thành thế nào, thread thực thi ra sao, CPU dùng registers/stack để chạy function thế nào, và khi chương trình cần kernel service thì control flow đi qua syscall boundary như thế nào.”

Đây mới là **Low-Level Mental Model**.

---

# 20. Day 1 có thể “nặng” hơn roadmap ban đầu

Và điều đó hoàn toàn ổn.

Với background hiện tại của bạn, Day 1 thực tế có thể trở thành một **mini chapter riêng**:

```text
DAY 1
├── C Memory Model
├── C → Executable
├── Assembly
├── ABI / Calling Convention
├── CPU Execution
├── Process
├── Thread
├── Virtual Memory
├── User/Kernel Boundary
├── Syscall
└── Kernel
```

Đây không còn là “1 ngày học hết”.

Nó là:

> **một knowledge cluster phải xây cho chắc.**

Hardcore mode nghĩa là **không nhất thiết hoàn thành cluster trong 24 giờ**. Bạn có thể đào xuống:

```text
Process
  ↓
PCB
  ↓
Context Switch
  ↓
Registers
  ↓
Stack
  ↓
Scheduler
```

rồi quay lên tiếp tục.

Miễn là ta không đánh đổi **hiểu sâu lấy checkbox**.

---

# 21. DAY 1 CORE QUESTION

Cuối cùng, mọi thứ hôm nay quy về một câu:

> **"Từ lúc tôi viết `./program` đến lúc CPU thực thi instruction của `main()`, chuyện gì thực sự xảy ra?"**

Nếu bạn có thể tự kể câu chuyện đó **từ C → binary → loader → process → thread → virtual memory → CPU → syscall → kernel** mà không cần học thuộc sơ đồ, thì Day 1 đã đạt mục tiêu.