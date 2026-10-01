Loader
  ↓
Process
  ↓
Thread
  ↓
CPU Execution
  ↓
Calling Convention

# PHASE B.1 — C COMPILATION PIPELINE & PREPROCESSOR

> [!abstract]  
> Câu hỏi trung tâm:
> 
> **Một file `hello.c` được biến thành thứ CPU có thể chạy như thế nào?**
> 
> Trong bài này, ta chưa đi sâu vào Assembly hay ELF. Ta xây cái "ống dẫn" trước, để khi xuống từng tầng sau, bạn biết chính xác mình đang đứng ở đâu.

---

# 1. Bắt đầu từ một sự thật rất đơn giản

Giả sử ta có:

```c
#include <stdio.h>

#define N 10

int main(void) {
    int x = N;
    printf("%d\n", x);
    return 0;
}
```

Ta chạy:

```bash
clang hello.c -o hello
```

và có:

```text
hello.c
   ↓
hello
```

Người mới dễ hình dung compiler làm một việc duy nhất:

```text
C → machine code
```

Nhưng thực tế cần tách thành nhiều bước.

---

# 2. Toàn bộ Compilation Pipeline

Mental model:

```text
                 hello.c
                    │
                    ↓
             PREPROCESSOR
                    │
                    ↓
            Expanded C Source
                    │
                    ↓
              COMPILER
                    │
                    ↓
               ASSEMBLY
                    │
                    ↓
               ASSEMBLER
                    │
                    ↓
               hello.o
                    │
                    ↓
                LINKER
                    │
                    ↓
              EXECUTABLE
```

Đừng cố nhớ 5 từ này như vocabulary.

Hãy nhớ **vai trò**:

```text
Preprocessor
    = sửa/chuẩn bị source

Compiler
    = hiểu C và sinh code thấp hơn

Assembler
    = biến Assembly thành machine code/object file

Linker
    = ghép các phần lại thành executable
```

Ta sẽ lần lượt chứng minh từng câu bằng experiment.

---

# 3. Trước tiên: `clang` đang làm gì?

Lệnh:

```bash
clang hello.c -o hello
```

không nhất thiết tương ứng với một thao tác duy nhất bên trong.

Có thể hình dung:

```text
clang driver
   ├── preprocess
   ├── compile
   ├── assemble
   └── link
```

`clang` mà bạn gõ ở terminal thường được gọi như một **compiler driver**.

Nó điều phối các bước cần thiết.

Điều này rất quan trọng:

> **"clang" là tên toolchain interface bạn gọi; bên dưới có nhiều stage khác nhau.**

---

# 4. Bây giờ tách từng bước bằng tay

Ta dùng cùng một file:

```c
#include <stdio.h>

#define N 10

int main(void) {
    int x = N;
    printf("%d\n", x);
    return 0;
}
```

## Bước 1 — Preprocess

```bash
clang -E hello.c -o hello.i
```

Kết quả:

```text
hello.c
  ↓
preprocessor
  ↓
hello.i
```

File `.i` là source đã qua preprocessing.

---

# 5. Preprocessor là gì?

Preprocessor là một chương trình xử lý source **trước khi compiler thực sự phân tích C theo nghĩa đầy đủ**.

Nó xử lý những directive bắt đầu bằng:

```text
#
```

Ví dụ:

```c
#include
#define
#if
#ifdef
#ifndef
#else
#endif
```

Đây gọi là **preprocessing directives**.

Điểm quan trọng:

> Preprocessor chưa phải compiler.

---

# 6. `#define` thực sự làm gì?

Ta có:

```c
#define N 10

int x = N;
```

Sau preprocessing, về ý tưởng, ta sẽ có:

```c
int x = 10;
```

Preprocessor đã thực hiện **macro replacement**.

Mental model:

```text
#define N 10

      N
      ↓
     10
```

Nó không "hiểu" rằng `N` là một integer variable.

Nó chỉ đang thực hiện phép biến đổi source theo luật preprocessing.

Đây là distinction quan trọng.

---

# 7. Macro không phải variable

Ví dụ:

```c
#define N 10
```

không tạo ra:

```text
memory location
```

cho `N`.

Không có chuyện:

```text
N
↓
RAM
```

như một biến runtime thông thường.

Thay vào đó:

```text
Source
   ↓
N → 10
   ↓
compiler nhìn thấy 10
```

Cho nên:

```c
#define N 10
```

và:

```c
int N = 10;
```

là hai cơ chế hoàn toàn khác nhau.

---

# 8. Macro Function

Ví dụ:

```c
#define SQUARE(x) ((x) * (x))
```

Khi viết:

```c
int y = SQUARE(5);
```

preprocessor có thể biến nó thành:

```c
int y = ((5) * (5));
```

Nhưng cần chú ý:

> Macro không phải function call.

Không có:

```text
call SQUARE
```

ở runtime.

SQUARE biến mất trước khi compiler thực sự compile biểu thức đó.

---

# 9. Nhưng macro có thể gây bug rất thú vị

Ví dụ:

```c
#define SQUARE(x) x * x
```

Ta viết:

```c
SQUARE(1 + 2)
```

Preprocessor có thể tạo:

```c
1 + 2 * 1 + 2
```

chứ không phải:

```c
(1 + 2) * (1 + 2)
```

Đó là lý do macro thường được parenthesize cẩn thận:

```c
#define SQUARE(x) ((x) * (x))
```

Đây là một bài học lớn:

> **Preprocessor không hiểu semantics như compiler.**

Nó đang biến đổi source text/token theo các luật riêng.

---

# 10. `#include` là gì?

Đây là chỗ cực kỳ đáng hiểu.

Ta viết:

```c
#include <stdio.h>
```

Nhiều người hình dung:

> "Compiler load thư viện `stdio`."

Không chính xác.

Ở mức đơn giản, preprocessing của `#include` giống như:

> **đưa nội dung thích hợp của header vào translation unit đang xử lý.**

Mental model:

```text
main.c
   +
stdio.h
   ↓
preprocessed source
```

Tức là `#include` là một cơ chế **source inclusion**.

---

# 11. Header có phải library không?

Không.

Đây là một phân biệt quan trọng.

```text
stdio.h
```

là header.

Nó chủ yếu cung cấp những thứ như:

```c
declaration
macro
type
...
```

Còn implementation của các function mà chương trình sử dụng có thể nằm ở library object/code được liên kết sau này.

Nói cách khác:

```text
Header
= compiler cần thông tin gì?

Library
= implementation ở đâu?
```

Hai thứ liên quan nhưng không đồng nhất.

---

# 12. Vì sao `printf` có thể được gọi?

Ta viết:

```c
printf("%d\n", x);
```

Compiler cần biết:

```text
printf là gì?
return type?
parameters?
```

Một declaration từ header giúp compiler biết interface đó.

Nhưng implementation của `printf` không phải chỉ vì bạn `#include <stdio.h>` mà được "copy nguyên function vào source".

Đây chính là cầu nối sau này đến:

```text
Compilation
↓
Object File
↓
Linking
↓
Library
```

---

# 13. Include Guard

Một header có thể vô tình được include nhiều lần.

Ví dụ:

```text
main.c
 ↓
a.h
 ↓
common.h
```

và đồng thời:

```text
main.c
 ↓
b.h
 ↓
common.h
```

Nếu `common.h` bị đưa vào nhiều lần, declarations/types có thể gây vấn đề tùy nội dung.

Một kỹ thuật truyền thống:

```c
#ifndef COMMON_H
#define COMMON_H

/* content */

#endif
```

Mental model:

```text
Lần 1:
COMMON_H chưa tồn tại
→ define
→ đọc content

Lần 2:
COMMON_H đã tồn tại
→ bỏ qua content
```

Hiện đại hơn, nhiều project dùng:

```c
#pragma once
```

nhưng ý tưởng cần hiểu là:

> Header guard ngăn nội dung header bị xử lý lặp trong cùng translation unit theo cách không mong muốn.

---

# 14. Translation Unit

Thuật ngữ này sẽ rất hay xuất hiện.

Một **translation unit** có thể hiểu đơn giản là:

> Một source file sau khi đã thực hiện preprocessing.

Ví dụ:

```text
hello.c
  +
stdio.h
  +
myheader.h
  +
macros
  ↓
Translation Unit
```

Đây là thứ compiler thực sự nhận để compile.

Điểm này giải thích tại sao:

```text
.c
```

không phải lúc nào cũng chính xác là:

> "toàn bộ source mà compiler nhìn thấy."

Compiler nhìn **translation unit sau preprocessing**.

---

# 15. Conditional Compilation

Ví dụ:

```c
#ifdef DEBUG
    printf("debug\n");
#endif
```

Nếu `DEBUG` được define:

```text
DEBUG = defined
↓
code giữ lại
```

Nếu không:

```text
DEBUG = undefined
↓
code bị loại khỏi translation unit
```

Ví dụ:

```bash
clang -DDEBUG hello.c
```

sẽ define `DEBUG`.

Mental model:

```text
Source
   ↓
"Build configuration"
   ↓
Chọn phần source nào tồn tại
   ↓
Compiler
```

---

# 16. Tại sao Conditional Compilation quan trọng?

Không chỉ vì build debug/release.

Nó còn được dùng cho:

```text
Operating System
Architecture
Compiler
Platform
Feature flags
```

Ví dụ:

```c
#ifdef __APPLE__
    /* macOS code */
#endif
```

hay:

```c
#ifdef __aarch64__
    /* ARM64-specific code */
#endif
```

Điều này đặc biệt thú vị với bạn vì bạn đang ở ARM64.

Một source code có thể:

```text
              C Source
                 │
        ┌────────┴────────┐
        ↓                 ↓
     ARM64             x86-64
        │                 │
   different code    different code
```

ngay từ preprocessing.

---

# 17. Sau preprocessing là Compiler

Bây giờ đến phần lớn hơn.

```text
hello.i
   ↓
Compiler
```

Compiler không đơn giản là:

> "dịch từng dòng C thành Assembly."

Nó phải **hiểu cấu trúc và ý nghĩa của chương trình**.

Một mental model hữu ích:

```text
Source
 ↓
Lexing
 ↓
Parsing
 ↓
Semantic Analysis
 ↓
Intermediate Representation
 ↓
Optimization
 ↓
Code Generation
 ↓
Assembly
```

Không phải compiler nào cũng triển khai chính xác y hệt mô hình trên, nhưng đây là mental model rất tốt.

---

# 18. Lexing — nhận diện các thành phần

Ví dụ:

```c
int x = 10;
```

compiler cần nhận ra những thành phần như:

```text
int
x
=
10
;
```

Các mảnh này thường được gọi là **tokens**.

Ví dụ:

```text
int      → keyword
x        → identifier
=        → operator
10       → literal
;        → punctuation
```

Lexing trả lời:

> "Tôi đang nhìn thấy những mảnh ngôn ngữ nào?"

---

# 19. Parsing — cấu trúc có hợp lệ không?

Compiler phải hiểu quan hệ giữa các token.

Ví dụ:

```c
x = a + b;
```

không chỉ là một chuỗi:

```text
x
=
a
+
b
```

Compiler cần hiểu cấu trúc kiểu:

```text
assignment
 ├── destination: x
 └── expression
      ├── a
      ├── +
      └── b
```

Đây là **syntax structure**.

Một representation thường được dùng để mô tả cấu trúc này là **Abstract Syntax Tree (AST)**.

---

# 20. AST

AST = Abstract Syntax Tree.

Với:

```c
x = a + b;
```

ta có thể hình dung:

```text
        =
       / \
      x   +
         / \
        a   b
```

Điểm quan trọng:

> AST biểu diễn cấu trúc/chức năng của code, không phải machine code.

Nó nằm ở giữa:

```text
source
  ↓
AST
  ↓
lower-level representation
```

---

# 21. Semantic Analysis

Syntax đúng chưa có nghĩa chương trình hợp lệ.

Ví dụ:

```c
int x;
x = "hello";
```

Cú pháp có thể trông đúng.

Nhưng compiler phải hỏi:

> `"hello"` có phù hợp với kiểu của `x` không?

Đây là một phần của **semantic analysis**.

Các câu hỏi kiểu:

```text
Type đúng không?
Identifier có tồn tại không?
Function có được khai báo không?
Scope có hợp lệ không?
...
```

---

# 22. Đây là lý do compiler không phải text replacement machine

Ví dụ:

```c
int x = 10;
```

Preprocessor không cần hiểu `int` là integer type theo nghĩa semantic.

Nhưng compiler phải hiểu.

So sánh:

```text
PREPROCESSOR
"N thay bằng 10"

COMPILER
"x là một object kiểu int,
assignment này hợp lệ,
expression này có type gì,
nên sinh code nào?"
```

Đây là ranh giới cực kỳ quan trọng.

---

# 23. Intermediate Representation — IR

Sau khi compiler hiểu chương trình, nó thường không nhảy thẳng vào machine instructions ngay.

Nó thường dùng một dạng biểu diễn trung gian:

```text
Intermediate Representation
```

Gọi tắt:

```text
IR
```

Mental model:

```text
C
 ↓
AST / semantic structures
 ↓
IR
 ↓
Optimization
 ↓
Machine-specific code
```

Tại sao cần IR?

Vì compiler muốn có một representation:

> đủ thấp để dễ optimize, nhưng chưa phụ thuộc hoàn toàn vào một CPU cụ thể.

---

# 24. Tại sao IR cực kỳ quan trọng với Reverse/Research?

Bạn đang học:

```text
C → Assembly
```

Nhưng thực tế compiler có rất nhiều tầng trung gian.

Ví dụ:

```text
C
 ↓
AST
 ↓
IR
 ↓
optimized IR
 ↓
x86-64
```

hoặc:

```text
C
 ↓
AST
 ↓
IR
 ↓
optimized IR
 ↓
ARM64
```

Ta thấy:

```text
                    IR
                 /      \
                ↓        ↓
             x86-64     ARM64
```

Đây là lý do một compiler có thể target nhiều architecture.

---

# 25. Optimization

Bây giờ compiler có IR.

Nó có thể biến đổi chương trình để:

- chạy nhanh hơn
    
- giảm code size
    
- giảm memory access
    
- tận dụng register
    
- loại bỏ computation không cần thiết
    
- thay đổi control flow
    

Ví dụ:

```c
int x = 10;
int y = x + 5;
return y;
```

Compiler có thể suy ra:

```c
return 15;
```

ở mức semantics phù hợp.

Đây gọi là một dạng **constant folding**.

---

# 26. Optimization không được phép tùy ý đổi ý nghĩa chương trình hợp lệ

Đây là nguyên tắc rất quan trọng:

```text
Source Program
      ↓
Optimization
      ↓
Different machine representation
```

nhưng phải bảo toàn behavior được yêu cầu đối với chương trình hợp lệ.

Cho nên:

```text
Same semantics
   ≠
Same instructions
```

Điều này sẽ trở thành một trong những research questions của chúng ta sau này.

---

# 27. Code Generation

Sau optimization, compiler cần target một architecture cụ thể.

Ví dụ:

```text
IR
 ↓
x86-64 backend
 ↓
x86-64 assembly
```

hoặc:

```text
IR
 ↓
AArch64 backend
 ↓
ARM64 assembly
```

Đây là lần đầu trong pipeline architecture trở nên rất rõ:

```text
                    C
                    ↓
                   IR
               ┌────┴────┐
               ↓         ↓
            x86-64     ARM64
```

---

# 28. Từ đây Assembly xuất hiện

Compiler có thể sinh:

```asm
add:
    add w0, w0, w1
    ret
```

nếu target là AArch64 và compiler quyết định dùng representation đó.

Hoặc target x86-64 sẽ có instruction set hoàn toàn khác.

Điều cần nhớ hôm nay:

> **Assembly là output của compiler backend, không phải ngôn ngữ mà C “dịch từng dòng” một cách máy móc.**

---

# 29. Một C statement có thể biến thành:

```text
0 instruction
1 instruction
5 instructions
50 instructions
```

tùy:

```text
Compiler
Optimization
Target architecture
Calling convention
Context
```

Ví dụ:

```c
int x = 10;
```

có thể:

- thực sự tạo instruction
    
- được fold vào computation khác
    
- chỉ tồn tại dưới dạng register value
    
- hoặc bị loại bỏ nếu không tạo observable effect
    

Đây chính là nơi source-level và machine-level bắt đầu tách nhau.

---

# 30. Một distinction rất quan trọng

## Source Code

```text
What programmer wrote
```

## AST / IR

```text
How compiler represents the program
```

## Assembly

```text
Architecture-oriented instructions
```

## Machine Code

```text
Encoded instructions/data
```

## Executable

```text
Machine code + data + binary metadata
```

Mental model:

```text
Human
 ↓
C
 ↓
Compiler representations
 ↓
Assembly
 ↓
Machine code
 ↓
Executable
 ↓
CPU
```

---

# 31. Mini Experiment 01 — Tự mình bóc pipeline

Tạo:

```text
phase_b_01.c
```

với:

```c
#include <stdio.h>

#define N 10

int add(int a, int b) {
    return a + b;
}

int main(void) {
    int x = N;
    printf("%d\n", add(x, 20));
    return 0;
}
```

---

## Bước 1 — Preprocess

```bash
clang -E phase_b_01.c -o phase_b_01.i
```

Mở:

```bash
less phase_b_01.i
```

hoặc:

```bash
vim phase_b_01.i
```

Quan sát:

```text
#define N 10
```

còn không?

Tìm:

```text
int x = ...
```

Nó còn `N` hay đã thành `10`?

---

# 32. Bước 2 — Chỉ compile, chưa assemble

```bash
clang -S phase_b_01.c -o phase_b_01.s
```

Bây giờ:

```text
phase_b_01.c
      ↓
compiler
      ↓
phase_b_01.s
```

Mở:

```bash
less phase_b_01.s
```

Đừng cố hiểu mọi instruction.

Chỉ tìm:

```text
add
main
```

và quan sát:

```text
function structure
instructions
registers
```

---

# 33. Bước 3 — Generate object file

```bash
clang -c phase_b_01.c -o phase_b_01.o
```

Bây giờ:

```text
phase_b_01.c
      ↓
   compile
      ↓
   assemble
      ↓
phase_b_01.o
```

Ta chưa link.

---

# 34. Bước 4 — Link

```bash
clang phase_b_01.o -o phase_b_01
```

Bây giờ:

```text
phase_b_01.o
      ↓
    linker
      ↓
 phase_b_01
```

Đến đây mới có executable hoàn chỉnh theo toolchain/OS target.

---

# 35. Một điều rất đáng chú ý

Ta vừa có:

```text
phase_b_01.c
phase_b_01.i
phase_b_01.s
phase_b_01.o
phase_b_01
```

Đây không phải 5 chương trình khác nhau.

Đó là:

> **năm representation/stage khác nhau của cùng một chương trình.**

```text
.c
 ↓
.i
 ↓
.s
 ↓
.o
 ↓
executable
```

Đây chính là backbone của Phase B.

---

# 36. Research Lens #1

Bây giờ bắt đầu nhìn pipeline bằng research mindset.

Ta có:

```text
Source
   ↓
Compiler
   ↓
Assembly
```

Đặt câu hỏi:

> **Compiler giữ lại bao nhiêu "ý nghĩa" của source code trong Assembly?**

Ví dụ:

```c
int add(int a, int b) {
    return a + b;
}
```

Ta có thể nhìn assembly.

Nhưng từ assembly:

> Có luôn luôn khôi phục được rằng source từng có function tên `add` không?

Không nhất thiết.

Từ đây xuất hiện:

```text
Symbol
Debug Information
Optimization
Inlining
Binary Analysis
Decompilation
```

Đây là một research direction thật sự.

---

# 37. Research Lens #2 — Optimization

Ta có thể làm:

```bash
clang -O0 -S phase_b_01.c -o O0.s
clang -O2 -S phase_b_01.c -o O2.s
```

sau đó:

```text
O0.s
vs
O2.s
```

Hỏi:

```text
Function còn giống nhau không?

Instruction count thay đổi không?

Compiler có inline add không?

Memory access thay đổi không?

Register usage thay đổi không?
```

Chưa cần kết luận.

Chỉ cần **quan sát và đặt câu hỏi**.

---

# 38. Research Lens #3 — Architecture

Trên cùng một source:

```text
                    C
                    │
                    ↓
                   IR
               ┌────┴─────┐
               ↓          ↓
            ARM64       x86-64
               │          │
               ↓          ↓
          Assembly A   Assembly B
```

Câu hỏi:

> Những đặc điểm nào của program invariant giữa hai architecture?

Đây là một câu hỏi rất gần với:

```text
Binary Analysis
Cross-Architecture Analysis
Malware Analysis
Vulnerability Detection
```

---

# 39. Một kiến thức cần sửa từ ngay bây giờ

Đừng nói:

> "Compiler dịch C sang Assembly."

Cách nói này **không sai trong giao tiếp cơ bản**, nhưng low-level thì chưa đủ.

Cách nghĩ tốt hơn:

```text
C source
 ↓
front-end
 ↓
compiler representations
 ↓
optimization
 ↓
backend
 ↓
target-specific machine code / assembly
```

Vì compiler đang thực hiện:

> **phân tích + biến đổi + sinh code**

chứ không phải translation 1-to-1.

---

# 40. Liên kết với Phase A

Phase A nói:

```text
C language
↓
Object
↓
Value
↓
Pointer
↓
Lifetime
```

Phase B bắt đầu hỏi:

```text
Compiler
↓
làm sao hiện thực những abstraction đó?
```

Ví dụ:

```c
int x = 10;
```

Phase A:

```text
x
→ object
→ type int
→ value 10
→ lifetime
```

Phase B:

```text
Compiler
↓
x có thực sự cần memory location không?
↓
hay có thể giữ ở register?
↓
hay constant-fold?
↓
nếu cần memory thì dùng instruction nào?
```

**Đây chính là cầu nối mà mình muốn bạn nắm.**

---

# 41. Liên kết với Reverse Engineering

Programmer nhìn:

```c
int x = a + b;
```

Compiler nhìn:

```text
AST / IR
```

CPU nhìn:

```text
instructions
```

Reverse engineer nhìn:

```text
instructions
 ↓
infer behavior
 ↓
infer high-level structure
```

Nên:

```text
C → Assembly
```

và:

```text
Assembly → inferred C-like semantics
```

là hai chiều gần như đối nghịch.

Đó là lý do học compiler pipeline sẽ trực tiếp giúp bạn học Reverse.

---

# 42. Liên kết với Security Research

Bây giờ ta có:

```text
C
 ↓
Compiler
 ↓
Optimization
 ↓
Binary
```

và có thể đặt:

```text
Research Question
```

Ví dụ:

> Compiler optimization ảnh hưởng thế nào đến khả năng phát hiện vulnerability từ binary?

Hoặc:

> Có thể nhận diện một function ở binary level dù symbol/debug information bị loại bỏ không?

Hoặc:

> Những đặc trưng nào vẫn ổn định khi cùng một source được compile cho các architecture khác nhau?

**Chưa phải lúc trả lời.**

Đó là những hạt giống research question.

---

# 43. Các thuật ngữ hôm nay cần thật sự hiểu

```text
Preprocessor
    ↓
Macro
    ↓
#include
    ↓
Translation Unit
    ↓
Compiler
    ↓
Token
    ↓
AST
    ↓
Semantic Analysis
    ↓
IR
    ↓
Optimization
    ↓
Code Generation
```

Không cần thuộc định nghĩa từng dòng.

Hãy hiểu **chúng nằm ở đâu trong dòng chảy**:

```text
source
 ↓
preprocess
 ↓
tokens
 ↓
AST
 ↓
semantic understanding
 ↓
IR
 ↓
optimization
 ↓
assembly
```

---

# 44. Common Misconceptions

## ❌ `#include` = link library

Không.

```text
#include
→ preprocessing/source inclusion
```

Linking là stage sau.

---

## ❌ `#define` tạo variable

Không.

Nó tạo macro.

---

## ❌ Macro là function

Không.

Macro được xử lý trước compiler semantics đầy đủ.

---

## ❌ Compiler chỉ dịch từng dòng

Không.

Compiler hiểu cấu trúc và ngữ nghĩa của chương trình, rồi thực hiện nhiều transformation.

---

## ❌ Assembly là machine code

Không hoàn toàn.

Assembly là **representation dạng text của các instruction/low-level constructs**; assembler mới biến nó thành machine-code encoding trong object file.

---

## ❌ `.o` là executable hoàn chỉnh

Không nhất thiết.

Object file thường còn cần linker xử lý để tạo executable hoặc một artifact liên kết phù hợp.

---

# 45. Self-Test

Không xem note.

### Q1

Khi chạy:

```bash
clang hello.c -o hello
```

hãy mô tả pipeline theo thứ tự.

---

### Q2

Tại sao:

```c
#define N 10
```

không tạo ra một memory location cho `N`?

---

### Q3

`#include <stdio.h>` và linking với library khác nhau như thế nào?

---

### Q4

Translation Unit là gì?

---

### Q5

Tại sao syntax đúng chưa đủ để compiler chấp nhận chương trình?

Cho một ví dụ về semantic error.

---

### Q6

AST tồn tại để làm gì?

---

### Q7

Tại sao compiler cần IR thay vì cứ từ C nhảy thẳng sang machine code?

---

### Q8

Tại sao cùng một C source có thể tạo ra:

```text
x86-64 assembly
ARM64 assembly
```

khác nhau nhưng vẫn biểu diễn cùng program semantics?

---

### Q9 — Low-Level

Với:

```c
int x = 10;
```

Phase A và Phase B nhìn câu này khác nhau như thế nào?

---

### Q10 — Research

Ta compile:

```text
-O0
vs
-O2
```

và thu được Assembly khác nhau.

**Chỉ từ observation này, tại sao chưa thể kết luận rằng `-O2` làm Reverse Engineering khó hơn?**

---

# 46. Mental Model cuối Phase B.1

```text
                    C SOURCE
                        │
                        ↓
                  PREPROCESSOR
                        │
             #include/#define/#if
                        │
                        ↓
                TRANSLATION UNIT
                        │
                        ↓
                    COMPILER
                        │
         ┌──────────────┼──────────────┐
         ↓              ↓              ↓
      Lexing         Parsing        Semantics
         │              │              │
         └──────────────┼──────────────┘
                        ↓
                       AST
                        ↓
                       IR
                        ↓
                  OPTIMIZATION
                        ↓
                 CODE GENERATION
                        │
                        ↓
                    ASSEMBLY
                        │
                    [next]
                        ↓
                  ASSEMBLER
                        │
                        ↓
                  OBJECT FILE
                        │
                    [next]
                        ↓
                    LINKER
                        │
                        ↓
                  EXECUTABLE
```

> [!important]  
> Hãy nhớ mạch:
> 
> **Preprocessor sửa source → Compiler hiểu và biến đổi program → Assembler biến Assembly thành machine code → Linker ghép các object/dependency thành executable.**
> 
> Và từ góc nhìn nghiên cứu:
> 
> **C abstraction → compiler representation → optimized low-level representation → binary**
> 
> chính là con đường chúng ta sẽ đi sâu trong toàn bộ Phase B.