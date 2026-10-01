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

# PHASE A — C → BINARY

# Part 1 — C Memory Model

> [!abstract]  
> Mục tiêu của bài này:
> 
> - Hiểu **một biến trong C thực sự là gì**
>     
> - Phân biệt **value, object, address, pointer**
>     
> - Hiểu **lifetime** của dữ liệu
>     
> - Hiểu tại sao có **stack, heap, global/static**
>     
> - Hiểu `malloc/free`
>     
> - Hiểu tại sao C rất mạnh nhưng cũng rất nguy hiểm về mặt security
>     
> 
> Đây là nền để đi tiếp đến:
> 
> `C → Assembly → Object File → Executable → Process → Memory`

---

# 1. Bắt đầu từ một dòng C cực kỳ đơn giản

```c
int x = 10;
```

Người mới thường nghĩ:

> "Có một biến `x` chứa số 10."

Điều đó đúng, nhưng **chưa đủ cho low-level**.

Ta phải hỏi tiếp:

```text
x là gì?
10 là gì?
x nằm ở đâu?
x chiếm bao nhiêu byte?
địa chỉ của x là gì?
x tồn tại trong bao lâu?
CPU truy cập x bằng cách nào?
```

Chính chuỗi câu hỏi này dẫn chúng ta vào C Memory Model.

---

# 2. `x` không phải là memory

Đây là phân biệt đầu tiên phải nắm.

Với:

```c
int x = 10;
```

ta có ít nhất ba khái niệm:

```text
x
10
memory location chứa x
```

### `10`

Là **giá trị** (value).

### `x`

Là tên mà source code dùng để tham chiếu đến một entity trong chương trình.

### Memory location

Là vùng lưu trữ thực tế được dùng để giữ representation của dữ liệu.

Ta có mental model:

```text
        x
        │
        ↓
   [ memory ]
   [   10   ]
```

Trong low-level, ta quan tâm:

> **x được biểu diễn ở đâu và bằng cách nào?**

---

# 3. Khái niệm quan trọng: Object

Trong ngữ cảnh C, một cách rất hữu ích để nghĩ về **object** là:

> Một vùng lưu trữ có kích thước, kiểu và thời gian tồn tại, có thể chứa một giá trị.

Ví dụ:

```c
int x = 10;
```

`x` gắn với một object có thể chứa giá trị kiểu `int`.

Ta có:

```text
Object x
├── Type: int
├── Value: 10
├── Size: sizeof(int)
└── Lifetime: tùy cách khai báo
```

Đây là khái niệm cực kỳ quan trọng.

Về sau khi học:

```text
pointer
memory corruption
use-after-free
buffer overflow
```

ta sẽ liên tục quay lại câu hỏi:

> **Object này đang tồn tại không? Nó chiếm vùng nhớ nào? Ai có quyền truy cập nó?**

---

# 4. Object khác Value

Ví dụ:

```c
int x = 10;
int y = 10;
```

Ta có:

```text
x → Object A → value 10

y → Object B → value 10
```

`x` và `y` có cùng value nhưng không phải cùng object.

Đây là một cách suy nghĩ rất quan trọng.

```text
Same value
    ≠
Same object
    ≠
Same memory location
```

---

# 5. Memory là một dãy byte

Để hiểu low-level, hãy tạm tưởng tượng memory như:

```text
Address        Byte
0x1000        0x00
0x1001        0x00
0x1002        0x00
0x1003        0x0A
0x1004        ...
0x1005        ...
```

Mỗi byte có một địa chỉ.

Một object có thể chiếm nhiều byte liên tiếp.

Ví dụ nếu:

```c
int x = 10;
```

và implementation của máy dùng:

```text
sizeof(int) = 4
```

thì có thể tưởng tượng:

```text
0x1000  ──┐
0x1001    │
0x1002    │  object x
0x1003  ──┘
```

Giá trị `10` được biểu diễn thành các byte theo representation của implementation.

---

# 6. Address

Một object tồn tại ở một vùng lưu trữ nào đó.

Ta có thể lấy địa chỉ của `x` bằng:

```c
&x
```

Ví dụ:

```c
#include <stdio.h>

int main() {
    int x = 10;

    printf("value   = %d\n", x);
    printf("address = %p\n", (void *)&x);

    return 0;
}
```

Ta có thể nhận:

```text
value   = 10
address = 0x16d...
```

Đừng quan trọng con số cụ thể.

Điều cần hiểu:

```text
x
 ↓
object
 ↓
memory location
 ↓
address
```

---

# 7. Address không phải Pointer

Hai khái niệm này rất gần nhau nhưng không nên trộn lẫn.

## Address

Là vị trí của một object trong memory.

## Pointer

Là một object có giá trị dùng để lưu/biểu diễn một địa chỉ tới object hoặc function phù hợp.

Ví dụ:

```c
int x = 10;
int *p = &x;
```

Ta có:

```text
x
┌─────────────┐
│      10     │
└─────────────┘
      ↑
      │
      │ address
      │
p ────────────┘
```

`p` cũng là một object.

Nó có value là địa chỉ của `x`.

Vì vậy:

```text
x  = object chứa int

p  = object chứa pointer
```

Đây là một insight rất quan trọng:

> **Pointer không phải “địa chỉ”. Pointer là một object chứa một giá trị dùng như địa chỉ.**

---

# 8. Dereference

Nếu:

```c
int x = 10;
int *p = &x;
```

thì:

```c
*p
```

có nghĩa là:

> Truy cập object mà `p` đang trỏ tới.

Ta có:

```text
p
↓
address của x
↓
x
↓
10
```

Do đó:

```c
printf("%d", *p);
```

sẽ đọc value của `x`.

Còn:

```c
*p = 20;
```

sẽ thay đổi object `x`.

Sau đó:

```text
x = 20
```

---

# 9. Đây là điểm C bắt đầu trở nên "low-level"

Ta có:

```c
int x = 10;
int *p = &x;
*p = 20;
```

Ở mức source code:

```text
x
p
*p
```

Ở mức mental model:

```text
         p
         │
         │ contains address
         ↓
      ┌───────┐
      │   x   │
      │  10   │
      └───────┘
```

Sau:

```c
*p = 20;
```

thì:

```text
         p
         │
         ↓
      ┌───────┐
      │   x   │
      │  20   │
      └───────┘
```

Đây chính là nền của:

- Linked list
    
- Tree
    
- Dynamic memory
    
- Function pointers
    
- Buffers
    
- Binary parsing
    
- Reverse engineering
    
- Memory corruption
    

---

# 10. `sizeof`

Muốn biết object chiếm bao nhiêu byte trong C, ta thường dùng:

```c
sizeof(x)
```

Ví dụ:

```c
printf("%zu\n", sizeof(x));
```

Nếu:

```text
sizeof(int) = 4
```

thì object `x` cần 4 bytes storage.

Nhưng nhớ:

> `sizeof(int) == 4` không phải luật của vũ trụ.

C chỉ quy định các quan hệ và giới hạn nhất định; kích thước cụ thể phụ thuộc implementation.

---

# 11. Type có vai trò gì?

Ví dụ:

```c
int x = 10;
char c = 'A';
double d = 3.14;
```

Chúng đều là object, nhưng type khác nhau.

Type giúp compiler biết cách diễn giải storage.

Ví dụ:

```text
int *
char *
double *
```

đều là pointer, nhưng pointer type cho compiler biết **object được trỏ tới được xem như kiểu gì**.

Điều này ảnh hưởng đến:

```c
*p
```

và:

```c
p + 1
```

---

# 12. Pointer Arithmetic

Giả sử:

```c
int arr[4] = {10, 20, 30, 40};
int *p = arr;
```

Ta có:

```text
p
↓
arr[0]
```

Nếu:

```c
p + 1
```

thì nó trỏ đến:

```text
arr[1]
```

Không phải đơn giản là:

> tăng địa chỉ thêm 1 byte.

Nếu:

```text
sizeof(int) = 4
```

thì về conceptual:

```text
p
 ↓
address A

p + 1
 ↓
address A + 4
```

Đây là lý do **type của pointer rất quan trọng**.

---

# 13. Array và Pointer không giống nhau

Một lỗi rất phổ biến:

> "Array là pointer."

Không đúng.

Ví dụ:

```c
int arr[4];
```

`arr` là một array object.

```text
┌────┬────┬────┬────┐
│ 10 │ 20 │ 30 │ 40 │
└────┴────┴────┴────┘
```

Còn:

```c
int *p = arr;
```

`p` là một pointer object.

Có quan hệ rất gần giữa chúng trong nhiều biểu thức, nhưng:

```text
Array ≠ Pointer
```

Ta sẽ đào kỹ hơn khi học C → Assembly.

---

# 14. Bây giờ đến câu hỏi quan trọng:

# Object tồn tại bao lâu?

Đây gọi là **lifetime**.

Hiểu đơn giản:

> Lifetime là khoảng thời gian object thực sự tồn tại để được truy cập theo quy tắc của C.

Ví dụ:

```c
void foo() {
    int x = 10;
}
```

`x` được tạo khi execution đi vào phạm vi thích hợp của nó và lifetime kết thúc khi execution rời khỏi đó.

Conceptually:

```text
foo() begins
    ↓
x exists
    ↓
x can be accessed
    ↓
foo() ends
    ↓
x's lifetime ends
```

Đây là điểm rất quan trọng.

---

# 15. Scope và Lifetime không giống nhau

Hai thuật ngữ rất dễ nhầm.

## Scope

Scope trả lời:

> "Tên `x` có thể được viết và compiler nhận ra ở đâu?"

## Lifetime

Lifetime trả lời:

> "Object mà `x` đại diện đang tồn tại trong khoảng thời gian nào?"

Đây là hai câu hỏi khác nhau.

---

# 16. Automatic Storage Duration

Ví dụ:

```c
void foo() {
    int x = 10;
}
```

`x` là một local variable thông thường.

Nó có **automatic storage duration**.

Mental model:

```text
enter foo
   ↓
storage for x exists
   ↓
use x
   ↓
leave foo
   ↓
x's lifetime ends
```

Trong implementation phổ biến, dữ liệu loại này thường được liên hệ với **stack**.

Nhưng:

> **C không nói rằng mọi automatic variable bắt buộc phải nằm trên stack.**

Compiler có thể đặt một giá trị trong register, tối ưu nó đi, hoặc biến đổi representation.

Đây là một điều phải nhớ khi bước sang Assembly.

---

# 17. Stack thực chất là gì?

Ở mức implementation phổ biến, mỗi thread có một vùng stack để hỗ trợ function calls.

Ví dụ:

```c
void foo() {
    int x = 10;
    bar();
}
```

Khi `foo()` gọi `bar()`, execution cần lưu và quản lý nhiều thông tin liên quan đến function call.

Stack là một cấu trúc rất thuận tiện cho việc này.

Mental model đơn giản:

```text
      Stack
┌──────────────────┐
│ frame of foo     │
├──────────────────┤
│ frame of caller  │
├──────────────────┤
│ ...              │
└──────────────────┘
```

Ta chưa cần học chi tiết stack frame hôm nay.

Nhưng hãy giữ:

> **Stack không phải “nơi chứa mọi biến local”.**

Nó là một phần của cơ chế hỗ trợ execution của thread.

---

# 18. Heap

Bây giờ:

```c
int *p = malloc(sizeof(int));
```

Ở đây chương trình yêu cầu runtime/environment cung cấp một vùng storage được cấp phát động.

Conceptually:

```text
malloc(...)
    ↓
allocated storage
    ↓
return address
    ↓
p
```

Ví dụ:

```c
int *p = malloc(sizeof(int));

*p = 42;
```

Mental model:

```text
Stack / local object:

p
┌──────────────┐
│ 0xABC...     │
└──────────────┘
       │
       ↓
Allocated storage:

┌──────────────┐
│      42      │
└──────────────┘
```

`p` và vùng storage mà nó trỏ tới **không phải cùng một object**.

---

# 19. Vì sao cần Heap?

Stack phù hợp với dữ liệu có lifetime gắn với execution flow của function.

Nhưng đôi lúc ta cần:

> "Tôi chưa biết trước kích thước hoặc tôi muốn dữ liệu tồn tại lâu hơn scope hiện tại."

Đó là lúc dynamic allocation hữu ích.

Ví dụ:

```c
int *create_value() {
    int *p = malloc(sizeof(int));

    if (p == NULL)
        return NULL;

    *p = 42;
    return p;
}
```

Ở đây:

```text
p
```

là local pointer.

Nhưng vùng storage mà `p` trỏ tới có lifetime khác.

Sau khi function return:

```text
local pointer p
→ lifetime ends

allocated object
→ vẫn tồn tại
```

cho đến khi:

```c
free(p);
```

---

# 20. `free`

`free(p)` nói với allocation mechanism rằng vùng storage được cấp phát trước đó không còn cần nữa.

Sau:

```c
free(p);
```

ta **không được tiếp tục sử dụng object đã được giải phóng như trước**.

Đây là nơi xuất hiện một vulnerability kinh điển:

# Use-After-Free

Ví dụ ý tưởng:

```c
int *p = malloc(sizeof(int));

*p = 42;

free(p);

printf("%d\n", *p);   // BUG
```

Sau `free(p)`, pointer `p` vẫn có thể còn giữ một bit pattern giống địa chỉ cũ.

Nhưng:

```text
Pointer value còn đó
        ≠
Object còn tồn tại
```

Đây là một insight cực kỳ quan trọng.

---

# 21. Dangling Pointer

Một pointer trỏ tới storage không còn hợp lệ cho việc sử dụng như object ban đầu có thể trở thành **dangling pointer**.

Mental model:

```text
p
↓
[ object ]

free(object)

p
↓
[ storage no longer valid ]
```

Điều đáng sợ là:

```text
p != NULL
```

vẫn có thể đúng.

Cho nên:

> `pointer != NULL` không có nghĩa là pointer đang trỏ tới một object hợp lệ.

---

# 22. Global và Static

Ví dụ:

```c
int global = 10;

void foo() {
    static int count = 0;
}
```

Hai object này có lifetime rất dài, thường xuyên suốt execution của chương trình.

Đây là **static storage duration**.

Conceptually:

```text
Program starts
     ↓
global exists
     ↓
functions run
     ↓
...
     ↓
Program ends
     ↓
global lifetime ends
```

Trong implementation phổ biến, những object này thường liên quan đến các vùng như:

```text
.data
.bss
```

Nhưng đây là cầu nối sang executable format; ta sẽ đào nó ở phần C → Executable.

---

# 23. String Literal

Ví dụ:

```c
char *p = "hello";
```

Có một điều rất quan trọng:

`"hello"` là string literal.

Đừng nghĩ đơn giản:

```text
char array bình thường
```

và đừng cố ghi vào nó:

```c
p[0] = 'H';    // không được phép
```

Việc sửa một string literal dẫn tới undefined behavior.

Thay vào đó:

```c
char s[] = "hello";
s[0] = 'H';
```

là một trường hợp khác: `s` là một array object có storage riêng.

Mental model:

```text
char *p = "hello";

p ─────────→ string literal

char s[] = "hello";

s ─────────→ array object chứa bản sao các ký tự
```

Đây là một ví dụ rất tốt cho việc:

> **Hai đoạn syntax trông giống nhau không có nghĩa memory semantics giống nhau.**

---

# 24. Memory Model không đồng nghĩa với Stack / Heap

Đây là điểm mình muốn bạn cực kỳ cẩn thận.

Ta thường vẽ:

```text
Stack
Heap
Data
Text
```

Nhưng:

> **C language specification không yêu cầu máy phải có đúng layout này.**

Đó là **một implementation model phổ biến**.

C language chủ yếu cho chúng ta abstraction về:

- Objects
    
- Values
    
- Types
    
- Storage duration
    
- Lifetime
    
- Pointers
    
- Access rules
    

Sau đó compiler + OS + architecture hiện thực abstraction đó.

Đây chính là cầu nối cực kỳ quan trọng:

```text
C language model
        ↓
Compiler
        ↓
Machine code
        ↓
OS / CPU
```

---

# 25. C có "Abstract Machine"

Một cách rất hay để hiểu C:

> C không bắt đầu bằng câu hỏi "RAM vật lý ở địa chỉ nào?"

Nó bắt đầu bằng một **abstract machine** — một mô hình trừu tượng để mô tả cách chương trình hợp lệ hoạt động.

Ví dụ:

```c
int x = 10;
x++;
```

C quan tâm:

```text
x là object
x có value
x có type int
x có lifetime
x có thể được truy cập hợp lệ
```

C không yêu cầu compiler phải thực hiện chính xác:

```text
RAM[0x1234] = 10
RAM[0x1234] = 11
```

Compiler được tự do tạo machine code miễn là behavior của chương trình vẫn phù hợp với các quy tắc của C.

---

# 26. Đây là lý do Optimization quan trọng

Ví dụ:

```c
int x = 10;

printf("%d\n", x);
```

Compiler có thể nhận ra cách tối ưu khác nhau.

Hoặc:

```c
int x = 10;
int y = x + 5;
return y;
```

Compiler có thể không thực sự tạo storage cho `x` theo cách bạn tưởng tượng.

Nó có thể:

```text
constant fold
register allocation
eliminate object
rearrange instructions
```

Điều này dẫn đến một principle rất quan trọng:

> **Source-level intuition không phải lúc nào cũng tương đương với machine-level reality.**

Đây chính là cửa vào của:

```text
Assembly
Reverse Engineering
Debugging
Compiler Optimization
Binary Analysis
```

---

# 27. Undefined Behavior

Đây là một khái niệm cực kỳ quan trọng với security.

Ví dụ:

```c
int arr[3] = {1, 2, 3};

printf("%d\n", arr[10]);
```

Đây là truy cập ngoài giới hạn của array.

Nó không phải:

> "C sẽ chắc chắn trả về rác."

Cách nói đúng hơn:

> **Chương trình đã vi phạm yêu cầu của ngôn ngữ, và behavior không còn được C chuẩn quy định.**

Đó là **undefined behavior (UB)**.

Compiler có thể đưa ra những kết quả rất khác nhau.

---

# 28. Tại sao Undefined Behavior liên quan Security?

Vì rất nhiều memory vulnerabilities bắt đầu từ việc chương trình thực hiện những access mà programmer nghĩ là "chắc vẫn chạy".

Ví dụ:

```text
Out-of-bounds
     ↓
Undefined / invalid behavior
     ↓
Memory corruption
     ↓
Unexpected program behavior
     ↓
Potential security impact
```

Nhưng nhớ:

> **Undefined behavior không đồng nghĩa tự động với exploitable vulnerability.**

Cần phân tích context.

---

# 29. Buffer Overflow bắt đầu từ đâu?

Ví dụ:

```c
char buf[8];

buf[8] = 'A';
```

`buf` có các phần tử:

```text
buf[0]
buf[1]
...
buf[7]
```

Nhưng code cố truy cập:

```text
buf[8]
```

Đây là access vượt giới hạn.

Mental model:

```text
Valid:
┌───┬───┬───┬───┬───┬───┬───┬───┐
│ 0 │ 1 │ 2 │ 3 │ 4 │ 5 │ 6 │ 7 │
└───┴───┴───┴───┴───┴───┴───┴───┘

          ↓

         buf[8]
            ❌
```

Muốn hiểu tại sao lỗi này đôi khi trở nên cực kỳ nguy hiểm, ta sẽ phải đi tiếp:

```text
Buffer
 ↓
Stack
 ↓
Stack Frame
 ↓
Calling Convention
 ↓
Return Address
 ↓
Assembly
```

Đó chính là lý do hôm nay chỉ cần hiểu **gốc memory model**, chưa nhảy vào exploitation.

---

# 30. Một mental model tốt hơn về "Stack và Heap"

Đừng học:

```text
Stack = local variables
Heap = malloc
```

Hãy học:

```text
Storage / Lifetime
        │
        ├── Automatic
        │      ↓
        │   thường gắn với
        │   function execution
        │
        ├── Static
        │      ↓
        │   tồn tại rất lâu
        │
        └── Allocated
               ↓
           malloc/free
```

Sau đó implementation có thể ánh xạ chúng vào:

```text
Stack
Global/Data
Heap
Registers
...
```

---

# 31. Memory Permissions

Ở mức OS/runtime, một vùng memory còn có thể có permission:

```text
Read
Write
Execute
```

Ví dụ conceptual:

```text
Code
R + X

Read-only data
R

Writable data
R + W
```

Một nguyên tắc security quan trọng là:

> Không phải vùng memory nào cũng nên vừa writable vừa executable.

Từ đây về sau ta sẽ gặp:

```text
NX
W^X
DEP
ASLR
```

Nhưng chưa cần học hôm nay.

---

# 32. Từ đây bắt đầu nhìn C bằng mắt của Security Researcher

Khi nhìn một đoạn code:

```c
char buf[32];
read(fd, buf, n);
```

Người mới hỏi:

> "Code này làm gì?"

Người làm low-level security bắt đầu hỏi:

```text
buf là object gì?

Kích thước bao nhiêu?

n có thể lớn hơn 32 không?

Ai kiểm soát n?

Lifetime của buf?

buf nằm ở đâu trong implementation?

Function này chạy trên thread nào?

read() có tạo system call không?

Dữ liệu sau đó đi đâu?

Có boundary nào tiếp theo không?
```

Đây chính là mindset mà chúng ta đang xây.

---

# 33. Mini Experiment 01

Tạo file:

```text
memory_01.c
```

Code:

```c
#include <stdio.h>
#include <stdlib.h>

int global_initialized = 10;
int global_uninitialized;

void foo(void) {
    int local = 20;
    static int local_static = 30;

    printf("&local          = %p\n", (void *)&local);
    printf("&local_static   = %p\n", (void *)&local_static);
    printf("&global_init    = %p\n", (void *)&global_initialized);
    printf("&global_uninit  = %p\n", (void *)&global_uninitialized);
}

int main(void) {
    int stack_var = 40;

    int *heap_var = malloc(sizeof(int));

    if (heap_var == NULL)
        return 1;

    *heap_var = 50;

    printf("&stack_var      = %p\n", (void *)&stack_var);
    printf("heap_var        = %p\n", (void *)heap_var);

    foo();

    free(heap_var);

    return 0;
}
```

Compile:

```bash
clang -Wall -Wextra -O0 memory_01.c -o memory_01
```

Chạy:

```bash
./memory_01
```

---

# 34. Điều cần quan sát

Bạn sẽ thấy các địa chỉ khác nhau:

```text
&stack_var
heap_var
&local
&local_static
&global_initialized
&global_uninitialized
```

Đừng vội học thuộc:

> "Địa chỉ nào là stack, địa chỉ nào là heap."

Mục tiêu của experiment là hỏi:

### Observation

```text
Những object nào có địa chỉ gần nhau?

Object nào khác xa?

local_static có hành vi giống local không?

global_initialized và global_uninitialized khác nhau thế nào?

heap allocation nằm ở đâu?
```

---

# 35. Research Connection

Experiment này chưa phải research.

Nó chỉ là:

> **Observation experiment**

Nhưng ta có thể biến nó thành research question:

```text
Observation:
Different storage categories appear
at different virtual addresses.

Question:
How stable is this layout across
different compiler optimization levels
and execution environments?
```

Rồi:

```text
-O0
vs
-O2
```

hoặc:

```text
macOS
vs
Linux
```

Đây là cách:

```text
Learning
   ↓
Observation
   ↓
Question
   ↓
Experiment
```

bắt đầu hình thành.

---

# 36. Self-Test

Không nhìn note.

### Q1

Trong:

```c
int x = 10;
int *p = &x;
```

`x`, `10`, `p`, `&x`, `*p` lần lượt đại diện cho điều gì?

---

### Q2

Tại sao nói:

```text
Pointer ≠ Address
```

?

---

### Q3

Phân biệt:

```text
Scope
Lifetime
```

---

### Q4

Sau:

```c
int *p = malloc(sizeof(int));
*p = 10;

free(p);
```

Điều gì còn tồn tại?

Điều gì không còn hợp lệ?

---

### Q5

Tại sao:

```c
p != NULL
```

không đảm bảo `p` đang trỏ tới một object hợp lệ?

---

### Q6

Tại sao câu:

> "Local variable luôn nằm trên stack"

không phải một phát biểu chính xác ở level của C?

---

### Q7

Tại sao:

```text
C Memory Model
```

không đồng nghĩa:

```text
Stack / Heap / RAM
```

?

---

### Q8 — Security

Vì sao hiểu:

```text
Object
↓
Address
↓
Lifetime
↓
Access
```

lại quan trọng khi nghiên cứu:

```text
Buffer Overflow
Use-After-Free
Memory Corruption
```

?

---

# 37. Mental Model cuối bài

Nếu chỉ nhớ một sơ đồ:

```text
                       C PROGRAM
                           │
                           ↓
                        OBJECT
                           │
              ┌────────────┼────────────┐
              ↓            ↓            ↓
            VALUE        TYPE        LIFETIME
              │                         │
              ↓                         ↓
           STORAGE                  khi nào tồn tại?
              │
              ↓
           ADDRESS
              │
              ↓
           POINTER
              │
              ↓
        ACCESS / DEREFERENCE
              │
              ↓
        MEMORY SEMANTICS
              │
              ↓
      ┌───────┼────────┐
      ↓       ↓        ↓
 Automatic  Static   Allocated
                         │
                         ↓
                    malloc/free
                         │
                         ↓
                 Memory Vulnerability
```

Và ở phía trên tất cả:

```text
C language abstraction
          ↓
       Compiler
          ↓
   Machine-level reality
```

> [!important]  
> **C không nói với bạn “địa chỉ RAM này chứa biến x”.**
> 
> C cho bạn một mô hình gồm **object, value, type, lifetime, pointer và các quy tắc truy cập**.
> 
> Compiler và hệ thống bên dưới hiện thực mô hình đó.
> 
> Muốn đi vào Low-Level Security, ta phải học cách nối hai thế giới:
> 
> **C abstraction ↔ machine reality.**