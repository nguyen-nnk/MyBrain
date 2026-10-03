***│   ├── Process State***
***│   ├── PID***
***│   ├── Address Space***
***│   ├── Resources***
***│   └── Process Lifecycle***

***│   ├── Thread vs Process***
***│   ├── Execution Context***
***│   ├── Registers***
***│   ├── Stack***
***│   └── Shared Address Space***

# PROCESS & THREAD — LOW-LEVEL EXECUTION MODEL

> [!abstract]  
> Mục tiêu:
> 
> - Hiểu chính xác **Program / Process / Thread** khác nhau thế nào.
>     
> - Hiểu process được OS quản lý bằng những thông tin gì.
>     
> - Hiểu Process State và Process Lifecycle.
>     
> - Hiểu Thread thực sự là gì và tại sao OS cần Thread.
>     
> - Hiểu quan hệ **Process ↔ Thread ↔ CPU ↔ Memory**.
>     
> - Hiểu Context Switch ở mức low-level.
>     
> - Hiểu Shared Memory, Race Condition và tại sao Thread vừa mạnh vừa nguy hiểm.
>     
> 
> Mental model cuối bài:
> 
> ```text
> Program
>    ↓
> Process
>    ↓
> Thread
>    ↓
> CPU execution
>    ↓
> Registers + RIP + RSP + Stack
> ```
> 
> Trong khi Process thường gắn với:
> 
> ```text
> Address Space
> Resources
> Security Context
> ```
> 
> Đây là một mental model dùng được trên nhiều hệ điều hành; chi tiết hiện thực cụ thể sẽ khác nhau giữa Linux, macOS, Windows,...

---

# 1. Quay lại câu hỏi từ Day 1

Ở Day 1, ta đã có:

```text
C Source
   ↓
Compiler
   ↓
Executable
   ↓
Loader
   ↓
Process
```

Nhưng tại thời điểm đó chúng ta mới chỉ nói:

> Process là một instance đang chạy của program.

Bây giờ phải đào sâu hơn.

Khi bạn chạy:

```bash
./program
```

OS không chỉ "mở file".

Nó phải tạo ra một execution environment để chương trình có thể hoạt động.

OS phải biết:

- Process này là ai?
    
- Nó đang chạy hay đang chờ?
    
- Nó có memory nào?
    
- Nó có file nào đang mở?
    
- Nó có quyền gì?
    
- Nó có những thread nào?
    
- Thread nào đang thực thi?
    
- Khi nào cần đưa CPU cho một thread khác?
    

Từ đây Process không còn là một khái niệm mơ hồ nữa.

---

# 2. Program → Process

Hãy phân biệt ba thứ:

```text
Program
Executable
Process
```

## Program

Là ý tưởng về một chương trình / tập hợp logic và code.

## Executable

Là một file chứa representation để hệ điều hành có thể dùng nó để khởi tạo việc thực thi.

Ví dụ:

```text
program
```

nằm trên storage.

## Process

Là một execution instance mà OS quản lý.

Ví dụ:

```text
program
```

có thể được chạy ba lần:

```text
          program
          /  |  \
         /   |   \
        ↓    ↓    ↓
       P1   P2   P3
```

Ba process có thể cùng thực thi cùng một executable, nhưng chúng có execution state và resource state riêng.

---

# 3. Process thực chất gồm những gì?

Đây là chỗ định nghĩa "process = program đang chạy" bắt đầu thiếu.

Một process thường liên quan đến ít nhất:

```text
Process
│
├── Virtual Address Space
├── One or more Threads
├── Open Resources
├── Security / Credential Context
├── Process Identity
└── OS-managed State
```

Ta có thể hiểu:

> **Process là một execution environment mà OS quản lý, trong đó có một hoặc nhiều thread thực thi.**

Đây là mental model tốt hơn nhiều so với:

> "Process là code đang chạy."

---

# 4. Process không tự chạy

Đây là một insight rất quan trọng.

Nghe câu:

> "Process A đang chạy."

thực ra hơi đơn giản hóa.

Ở nhiều hệ điều hành hiện đại, đơn vị thực sự được scheduler đưa lên CPU là **thread**.

Ta có:

```text
Process A
┌───────────────────────┐
│ Address Space         │
│ Resources             │
│                       │
│ Thread A1             │
│ Thread A2             │
│ Thread A3             │
└───────────────────────┘
```

CPU tại một thời điểm đang thực thi:

```text
Thread A2
```

chứ không phải một khái niệm mơ hồ gọi là "Process A".

Vì vậy:

```text
Process
    =
resource / protection context

Thread
    =
execution context
```

Đây là một mental model rất mạnh.

---

# 5. Thread là gì?

Một Thread là một **dòng thực thi** trong process.

Ví dụ process có:

```text
Thread A
Thread B
Thread C
```

Mỗi thread có execution state riêng.

Đặc biệt, mỗi thread cần có những thứ như:

```text
Register state
Instruction Pointer
Stack
Scheduling state
```

Do đó:

```text
Process
┌──────────────────────────────┐
│ Shared                         │
│ - Address Space                │
│ - Heap                         │
│ - Global Data                  │
│ - Many Resources               │
│                               │
│ Thread A                       │
│ - Registers                    │
│ - RIP                          │
│ - Stack                        │
│                               │
│ Thread B                       │
│ - Registers                    │
│ - RIP                          │
│ - Stack                        │
└──────────────────────────────┘
```

Đây là mấu chốt của Process vs Thread.

---

# 6. Tại sao cần Thread?

Hãy tưởng tượng một ứng dụng phải làm ba việc:

```text
Network
Render
Background work
```

Nếu chỉ có một execution flow:

```text
A
↓
network
↓
render
↓
background
↓
...
```

một công việc chặn có thể khiến những việc khác phải chờ.

Thread cho phép process có nhiều execution flows.

```text
Process
├── Thread A → network
├── Thread B → rendering
└── Thread C → background work
```

Từ đó process có thể khai thác concurrency và, trên hệ thống nhiều core, có thể thực sự chạy nhiều thread đồng thời.

---

# 7. Concurrency ≠ Parallelism

Hai thuật ngữ rất dễ nhầm.

## Concurrency

Nhiều execution flows cùng tiến triển trong cùng một khoảng thời gian.

Có thể xảy ra dù chỉ có một CPU core bằng cách chuyển đổi giữa các thread.

Ví dụ:

```text
Time →

A A A B B A A C C B B
```

CPU đang xen kẽ các thread.

## Parallelism

Nhiều execution flows thực sự chạy cùng lúc trên nhiều execution resources.

Ví dụ:

```text
Core 1 → Thread A
Core 2 → Thread B
Core 3 → Thread C
```

Vì vậy:

```text
Concurrency
≠
Parallelism
```

Nhưng nhiều hệ thống hiện đại sử dụng cả hai.

---

# 8. Process Identity

OS cần nhận diện từng process.

Một khái niệm quen thuộc là:

```text
PID
```

Process ID.

Ví dụ:

```bash
ps
```

hoặc:

```bash
ps aux
```

có thể cho ta thấy thông tin về các process.

Conceptually:

```text
PID 1234 → process A
PID 5678 → process B
```

PID là một phần của process identity, không phải toàn bộ process.

---

# 9. Parent và Child Process

Nhiều hệ điều hành dùng quan hệ cha-con giữa process.

Ví dụ:

```text
Shell
  │
  ├── Process A
  │
  └── Process B
```

Một process có thể tạo process khác.

Từ đây xuất hiện:

```text
Parent Process
Child Process
Process Tree
```

Đây cực kỳ quan trọng trong:

- OS
    
- Process management
    
- Malware Analysis
    
- Forensics
    

Ví dụ một malware có thể tạo:

```text
malware.exe
   ↓
cmd.exe
   ↓
powershell.exe
```

Process tree khi đó trở thành một dấu vết hành vi rất có giá trị.

---

# 10. Process Creation

Có nhiều cách OS hỗ trợ process creation tùy hệ điều hành.

Trong Unix-like systems, một mô hình kinh điển là:

```text
fork()
```

Mental model:

```text
Parent
  ↓
fork()
  ↓
Child
```

Sau đó một child có thể thay đổi program image bằng cơ chế kiểu:

```text
exec(...)
```

Ta có:

```text
Parent
  ↓
fork
  ↓
Child
  ↓
exec
  ↓
một program khác
```

Điểm quan trọng:

> `fork()` và `exec()` là hai ý tưởng khác nhau.

`fork()` tạo một process mới theo semantics của hệ thống.

`exec()` thay thế program image của process bằng một executable khác.

Không nên học:

```text
fork = chạy program mới
```

một cách đơn giản hóa như vậy.

---

# 11. Process State

Một process/thread không phải lúc nào cũng đang chạy trên CPU.

Nó có thể ở nhiều trạng thái.

Mental model đơn giản:

```text
           created
              ↓
            Ready
              ↓
           Running
          /       \
         /         \
        ↓           ↓
     Waiting      Exit
        │
        ↓
      Ready
```

## Ready

Sẵn sàng chạy nhưng hiện tại chưa được CPU chọn.

## Running

Đang được CPU thực thi.

## Waiting / Blocked

Không thể tiếp tục cho đến khi một sự kiện xảy ra.

Ví dụ:

```text
chờ I/O
chờ lock
chờ một event
```

Điều cực kỳ quan trọng:

> "Không chạy" không đồng nghĩa "đã chết".

---

# 12. Tại sao một thread phải Waiting?

Ví dụ:

```text
Thread A
   ↓
read(file)
   ↓
data chưa sẵn sàng
```

Thread có thể không cần chiếm CPU trong lúc chờ.

OS có thể:

```text
Thread A → Waiting
Thread B → Running
```

Khi dữ liệu sẵn sàng:

```text
Thread A → Ready
```

để scheduler có thể chọn nó chạy tiếp.

Đây là một trong những lý do multitasking hoạt động hiệu quả.

---

# 13. Scheduler

Bây giờ xuất hiện một câu hỏi:

> Nếu có 100 thread nhưng chỉ có 8 CPU cores thì ai được chạy?

OS cần **scheduler**.

Scheduler quyết định thread nào được cấp cơ hội sử dụng CPU.

Conceptually:

```text
          Runnable Threads
               │
               ↓
          Scheduler
               │
      ┌────────┼────────┐
      ↓        ↓        ↓
   Thread A Thread B Thread C
      │
      ↓
     CPU
```

Scheduler không phải "CPU scheduler" theo nghĩa CPU tự chọn thread.

OS/kernel quản lý việc scheduling.

---

# 14. Time Slice

Một thread không nhất thiết được giữ CPU mãi mãi.

Hệ thống có thể cho nó một khoảng thời gian thực thi rồi chuyển sang thread khác.

Ví dụ:

```text
Time →
A A A A | B B B B | C C C C | A A A A
```

Đây là mental model của time slicing.

Các hệ điều hành hiện đại phức tạp hơn rất nhiều, nhưng ý tưởng nền là:

> **CPU là tài nguyên được scheduler phân phối giữa các runnable threads.**

---

# 15. Context Switch

Bây giờ quay lại kiến thức hôm qua.

Ta đã học:

```text
RAX
RBX
RIP
RSP
RFLAGS
```

Giả sử CPU đang chạy:

```text
Thread A
```

và OS muốn chuyển sang:

```text
Thread B
```

CPU không thể chỉ nói:

> "OK, chạy B."

Vì CPU đang có state của A:

```text
RIP_A
RSP_A
RAX_A
RBX_A
...
```

Thread B lại có state khác:

```text
RIP_B
RSP_B
RAX_B
RBX_B
...
```

Vì vậy hệ thống cần cơ chế **lưu/khôi phục execution state**.

Đó là ý tưởng của:

# Context Switch

Mental model:

```text
Thread A
   │
   ↓
save CPU context
   │
   ↓
load Thread B context
   │
   ↓
Thread B executes
```

---

# 16. Vì sao Context Switch là cầu nối Process/Thread ↔ Assembly?

Vì những thứ ta vừa học:

```text
RIP
RSP
Registers
Flags
```

không còn là lý thuyết Assembly nữa.

Chúng trở thành:

```text
Thread execution context
```

Ta có:

```text
Thread
  ↓
CPU Context
  ↓
Registers
RIP
RSP
Flags
  ↓
Context Switch
```

Đây là một trong những điểm quan trọng nhất của toàn bộ Low-Level roadmap.

---

# 17. Process Control Block — PCB

OS cần lưu thông tin về process.

Một cấu trúc quản lý conceptual thường được gọi là:

# Process Control Block (PCB)

Tùy OS, implementation thực tế khác nhau, nhưng mental model có thể gồm:

```text
PCB
│
├── Process ID
├── State
├── Scheduling information
├── Memory-management information
├── Resource information
├── Security information
└── References to execution contexts
```

Không nên nghĩ PCB nhất thiết là một `struct PCB` duy nhất giống hệt nhau ở mọi OS.

Đây là **conceptual model**.

---

# 18. Thread Control Information

Tương tự, OS phải quản lý execution state của thread.

Có thể cần:

```text
Thread
│
├── Register state
├── Instruction Pointer
├── Stack information
├── Scheduling state
└── Thread-specific data
```

Mental model:

```text
Process
│
├── Process-level state
│
├── Thread A
│     ├── RIP
│     ├── RSP
│     ├── Registers
│     └── Stack
│
└── Thread B
      ├── RIP
      ├── RSP
      ├── Registers
      └── Stack
```

---

# 19. Đây là điểm rất quan trọng:

# Process và Thread chia sẻ gì?

Giả sử:

```text
Process P
```

có:

```text
Thread A
Thread B
```

Hai thread thường cùng nhìn thấy:

```text
shared address space
shared heap
shared global variables
many process resources
```

nhưng mỗi thread có:

```text
own registers
own instruction pointer
own stack
```

Mental model:

```text
                PROCESS
        ┌─────────────────────┐
        │ Shared              │
        │ ├── Address Space   │
        │ ├── Heap            │
        │ ├── Globals         │
        │ └── Resources       │
        │                     │
        │ Thread A            │
        │ ├── Registers       │
        │ ├── RIP             │
        │ └── Stack           │
        │                     │
        │ Thread B            │
        │ ├── Registers       │
        │ ├── RIP             │
        │ └── Stack           │
        └─────────────────────┘
```

Đây là sự khác biệt cốt lõi.

---

# 20. Tại sao mỗi Thread phải có Stack riêng?

Giả sử Thread A đang ở:

```c
void foo() {
    int x = 10;
}
```

và Thread B cũng đang gọi function.

Nếu chúng sử dụng cùng một stack để lưu local execution state:

```text
Thread A
Thread B
     ↓
same stack
```

chúng sẽ đè execution state của nhau.

Do đó mỗi thread thường có stack riêng.

Conceptually:

```text
Thread A → Stack A
Thread B → Stack B
Thread C → Stack C
```

Trong khi:

```text
Heap
Globals
Code
```

thường được chia sẻ trong cùng process.

---

# 21. Đây là nơi Race Condition xuất hiện

Giả sử:

```c
int counter = 0;
```

Hai thread cùng chạy:

```c
counter++;
```

Người mới nghĩ:

```text
A tăng
↓
counter = 1

B tăng
↓
counter = 2
```

Nhưng machine-level không nhất thiết đơn giản là một operation duy nhất.

Có thể conceptualize:

```text
READ counter
ADD 1
WRITE counter
```

Nếu hai thread xen kẽ:

```text
Thread A: READ 0
Thread B: READ 0
Thread A: ADD 1
Thread B: ADD 1
Thread A: WRITE 1
Thread B: WRITE 1
```

Kết quả cuối:

```text
counter = 1
```

thay vì:

```text
counter = 2
```

Đây gọi là một dạng **race condition**.

---

# 22. Vì sao Race Condition là vấn đề security?

Trong chương trình bình thường:

```text
Race Condition
↓
Wrong result
```

Trong security:

```text
Race Condition
↓
Timing-dependent behavior
↓
Security check / resource state không đồng bộ
↓
Potential security vulnerability
```

Một ví dụ nổi tiếng về mặt khái niệm là:

```text
check
  ↓
use
```

Nếu trạng thái thay đổi giữa lúc check và lúc use:

```text
check
  ↓
[state changes]
  ↓
use
```

thì assumption ban đầu có thể không còn đúng.

Đây là lý do concurrency trở thành một phần của security research.

---

# 23. Synchronization

Nếu nhiều thread cùng truy cập shared state:

```text
Thread A ──┐
           ├──→ Shared Data
Thread B ──┘
```

ta cần cơ chế đồng bộ hóa khi semantics của chương trình yêu cầu.

Ví dụ:

```text
Mutex
Semaphore
Condition Variable
Atomic Operation
Read-Write Lock
```

Không cần học chi tiết ngay.

Mental model trước:

> **Shared memory tạo concurrency, concurrency tạo ra nhu cầu synchronization.**

---

# 24. Deadlock

Synchronization giải quyết một loại vấn đề nhưng lại tạo ra vấn đề khác.

Ví dụ:

```text
Thread A:
lock(A)
wait for B

Thread B:
lock(B)
wait for A
```

Kết quả:

```text
A waits B
B waits A
```

Không thread nào tiến lên.

Đây là **deadlock**.

Mental model:

```text
A → waiting B
↑          ↓
└── waiting┘
```

Deadlock không nhất thiết là security vulnerability, nhưng nó là một phần rất quan trọng của concurrent systems.

---

# 25. Process Isolation

Bây giờ so sánh hai process:

```text
Process A
Process B
```

Thông thường chúng không trực tiếp chia sẻ cùng một address space như các thread trong cùng process.

Conceptually:

```text
Process A
    ↓
Address Space A

Process B
    ↓
Address Space B
```

Điều này tạo ra một lớp **isolation**.

Đây là một trong những lý do process abstraction rất quan trọng với OS security.

---

# 26. Process vs Thread

Đây là bảng cần hiểu, không phải học thuộc:

||Process|Thread|
|---|---|---|
|Vai trò chính|Resource / protection context|Execution context|
|Address space|Thường có riêng|Chia sẻ với thread cùng process|
|Heap|Riêng theo process|Chia sẻ trong process|
|Global data|Riêng theo process|Chia sẻ trong process|
|Registers|Gắn với execution context|Riêng|
|RIP|Gắn với thread đang chạy|Riêng|
|Stack|Process có thể có nhiều stack thông qua threads|Mỗi thread thường có stack riêng|
|PID/TID|Process có identity|Thread có identity riêng tùy OS|
|Isolation|Cao hơn|Thấp hơn trong cùng process|
|Communication|Thường cần IPC/shared mechanisms|Có thể chia sẻ memory trực tiếp|

Điểm quan trọng nhất:

```text
Process
→ isolation / resources

Thread
→ execution
```

---

# 27. Một mental model cực mạnh

Hãy tưởng tượng process là:

```text
         PROCESS
┌──────────────────────┐
│      WORLD           │
│                      │
│ Memory               │
│ Files                │
│ Permissions          │
│ Resources            │
│                      │
│ Thread A ── executes │
│ Thread B ── executes │
│ Thread C ── executes │
└──────────────────────┘
```

Process cung cấp **thế giới mà execution diễn ra trong đó**.

Thread là **dòng execution chạy bên trong thế giới đó**.

Đây chỉ là mental model, không phải định nghĩa chuẩn duy nhất; nhưng nó cực kỳ hữu ích.

---

# 28. Context Switch nhìn từ Process/Thread

Giả sử:

```text
Core 1
  ↓
Thread A
```

OS chuyển sang:

```text
Thread B
```

Conceptually:

```text
Thread A
    ↓
save context
    ↓
scheduler decision
    ↓
load Thread B context
    ↓
restore RIP / RSP / registers
    ↓
Thread B runs
```

Nếu A và B thuộc hai process khác nhau, việc chuyển context còn có thể liên quan đến thay đổi address-space state.

Đây là nơi **Process → Thread → CPU → Virtual Memory** bắt đầu gặp nhau.

---

# 29. Khi Process có nhiều Thread

Ví dụ:

```text
Process P
│
├── Thread 1
│    └── Stack 1
│
├── Thread 2
│    └── Stack 2
│
└── Thread 3
     └── Stack 3
```

Tất cả có thể chia sẻ:

```text
Code
Global Data
Heap
Address Space
```

Nhưng mỗi thread có:

```text
RIP
RSP
Registers
Stack
Execution state
```

Đây là mental model nên thuộc lòng.

---

# 30. Từ Process & Thread sang Virtual Memory

Bây giờ hãy đặt một câu hỏi cực hay:

> Nếu Process A và Process B có address space riêng, OS làm thế nào để tạo ra sự "riêng biệt" đó?

Ta đã chạm tới câu trả lời hôm trước:

```text
Virtual Memory
```

Conceptually:

```text
Process A
Virtual Address Space A
        ↓
Page Tables
        ↓
Physical Memory

Process B
Virtual Address Space B
        ↓
Page Tables
        ↓
Physical Memory
```

Vì vậy Process/Thread hôm nay chưa kết thúc ở chính nó.

Nó mở cửa sang:

```text
Process
  ↓
Address Space
  ↓
Virtual Memory
```

---

# 31. Process + Thread + Security

Bây giờ ta có một security map:

```text
Process
 │
 ├── Isolation
 │
 ├── Permissions
 │
 ├── Resource ownership
 │
 └── Address space
        │
        ↓
Virtual Memory
```

và:

```text
Thread
 │
 ├── Shared memory
 │
 ├── Concurrency
 │
 ├── Race condition
 │
 └── Synchronization
```

và:

```text
CPU Context
 │
 ├── Registers
 ├── RIP
 ├── RSP
 └── Flags
```

Ba nhánh này sau đó sẽ hội tụ:

```text
Process
    +
Thread
    +
CPU
    +
Virtual Memory
    ↓
Low-Level Security
```

---

# 32. Malware Analysis Connection

Đây là nơi background Reverse/Forensics của bạn bắt đầu có giá trị.

Một malware sample không chỉ được hỏi:

> "Binary này chứa instruction gì?"

Ta còn quan sát:

```text
Process
 ↓
Process Creation
 ↓
Child Process
 ↓
Thread Creation
 ↓
Memory
 ↓
File Activity
 ↓
Network Activity
 ↓
System Call / API Activity
```

Ví dụ:

```text
malware
  ↓
spawn process
  ↓
create thread
  ↓
allocate memory
  ↓
execute payload
```

Lúc đó Process Tree và Thread behavior trở thành một phần của behavioral analysis.

---

# 33. Forensics Connection

Trong forensic analysis:

```text
Process
↓
PID
↓
Parent process
↓
Creation time
↓
Memory
↓
Open resources
↓
Execution behavior
```

Ta không chỉ hỏi:

> "File nào tồn tại?"

mà hỏi:

> "Process nào đã tồn tại và nó đã làm gì?"

Đây là sự khác nhau giữa nhìn filesystem và nhìn **runtime state**.

---

# 34. Research Connection

Đến đây ta có thể bắt đầu nhìn thấy các research question:

### RQ Candidate 1

> Làm thế nào phát hiện process behavior bất thường từ process tree?

### RQ Candidate 2

> Có thể phân loại malware dựa trên thread/process behavior không?

### RQ Candidate 3

> Làm thế nào phát hiện race-condition vulnerabilities tự động?

### RQ Candidate 4

> Có thể sử dụng system-call sequence để mô hình hóa process behavior không?

### RQ Candidate 5

> Làm thế nào bảo toàn security khi nhiều threads chia sẻ memory?

Chưa cần trả lời.

Ta chỉ đang học cách:

```text
Concept
 ↓
System behavior
 ↓
Security problem
 ↓
Research question
```

---

# 35. Common Misconceptions

## ❌ Process = Thread

Không.

```text
Process
→ resource / isolation context

Thread
→ execution context
```

---

## ❌ Process là thứ scheduler trực tiếp chạy theo nghĩa đơn giản

Trong nhiều OS hiện đại, scheduler chọn **threads** làm đơn vị thực thi.

---

## ❌ Thread có memory riêng

Không nên nói như vậy.

Thread thường có:

```text
own stack
own registers
own execution state
```

nhưng chia sẻ address space của process.

---

## ❌ Hai thread cùng process hoàn toàn độc lập

Không.

Chúng chia sẻ rất nhiều state.

Chính điều này tạo ra concurrency bugs.

---

## ❌ Process hoàn toàn cô lập mọi thứ

Không.

Processes có thể giao tiếp thông qua các cơ chế IPC và shared memory được OS hỗ trợ.

---

## ❌ Context switch chỉ xảy ra giữa processes

Không.

Context switch có thể xảy ra giữa threads.

---

# 36. Self-Test

### Q1

Phân biệt:

```text
Program
Executable
Process
Thread
```

### Q2

Tại sao nói:

```text
Process ≈ resource/protection context
Thread ≈ execution context
```

?

### Q3

Một process có thể có nhiều thread không?

Nếu có, chúng chia sẻ những gì?

### Q4

Tại sao mỗi thread cần stack riêng?

### Q5

Tại sao scheduler thường chọn thread thay vì "process" như một execution flow duy nhất?

### Q6

Giải thích Context Switch bằng kiến thức Register + RIP + RSP của hôm trước.

### Q7

Tại sao hai thread cùng process có thể tạo Race Condition?

### Q8

Tại sao process isolation quan trọng đối với security?

### Q9

Hãy nối:

```text
Process
Thread
CPU
Virtual Memory
```

thành một câu chuyện duy nhất.

### Q10 — Low-Level

Giả sử:

```text
Thread A:
RIP = 0x1000
RSP = 0x8000

Thread B:
RIP = 0x5000
RSP = 0xA000
```

CPU đang chạy A và scheduler quyết định chuyển sang B.

Ở mức conceptual, hệ thống phải làm gì để B tiếp tục được đúng từ execution state của B?

---

# 37. Mental Model cuối bài

```text
                         PROGRAM
                            │
                            ↓
                         PROCESS
              ┌─────────────┼─────────────┐
              ↓             ↓             ↓
        Address Space    Resources    Security Context
              │
              │
       ┌──────┴──────┐
       ↓             ↓
   Thread A       Thread B
       │             │
       ↓             ↓
    Registers     Registers
    RIP           RIP
    RSP           RSP
    Stack         Stack
       │             │
       └──────┬──────┘
              ↓
             CPU
              │
              ↓
         Execution
              │
       ┌──────┴──────┐
       ↓             ↓
   Context       Scheduling
    Switch
       │
       ↓
Virtual Memory / Kernel
```

> [!important]  
> Hãy giữ ba câu:
> 
> **Process tạo ra một execution environment.**
> 
> **Thread là một execution flow bên trong environment đó.**
> 
> **CPU thực thi thread bằng cách duy trì execution state như registers, RIP, RSP và flags.**
> 
> Từ đây, Context Switch nối Thread với CPU; Virtual Memory nối Process với memory; Synchronization nối Thread với shared state; và tất cả cùng mở ra Low-Level Security.

---

# 38. Vị trí của chúng ta trong roadmap

```text
Phase A
C Memory Model                         ✅
       ↓
Phase B.1
Compilation Pipeline                   ✅
       ↓
Phase B.2
CPU / Register / Execution Model       ✅ cơ bản
       ↓
Process & Thread                       ← BẠN ĐANG Ở ĐÂY
       ↓
Virtual Memory
       ↓
User / Kernel Boundary
       ↓
System Call
       ↓
Kernel
       ↓
Low-Level Security
```

Phase này chưa cần kết thúc chỉ vì bạn thuộc định nghĩa Process/Thread. **KPI thực sự của phần này là bạn có thể nhìn một chương trình đang chạy và tưởng tượng được bên dưới có `Process → Threads → CPU contexts → shared address space` như thế nào.**