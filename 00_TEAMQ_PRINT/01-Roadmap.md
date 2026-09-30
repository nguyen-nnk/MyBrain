# TEAMQ — RESEARCH SPRINT

## Low-Level Security → Security Research

### Thời gian: 30/09 → 10/10/2026

> [!abstract] Mục tiêu  
> Không cố “học hết An toàn Thông tin” trong 10 ngày.
> 
> Mục tiêu là biến nền tảng hiện có thành một profile có khả năng **bắt đầu nghiên cứu**:
> 
> **Hiểu hệ thống → hiểu security problem → đọc paper → tái hiện thí nghiệm nhỏ → tự đặt câu hỏi → trình bày được mình muốn nghiên cứu gì.**

---

# 1. Research Strategy

## 1.1. Hai đường ray chạy song song

### TRACK A — BUILD DEPTH

Đào sâu nền tảng Low-Level:

```text
C/C++
  ↓
System Programming
  ↓
OS / Process / Memory
  ↓
Assembly
  ↓
ELF / Binary
  ↓
Calling Convention
  ↓
Debugging
  ↓
Software Vulnerability
  ↓
Fuzzing
  ↓
Program Analysis
```

### TRACK B — LEARN TO RESEARCH

Song song tập:

```text
Read Paper
    ↓
Understand Problem
    ↓
Understand Baseline
    ↓
Understand Experiment
    ↓
Reproduce
    ↓
Measure
    ↓
Find Limitation
    ↓
Ask New Question
```

Hai track phải luôn gặp nhau.

Ví dụ:

```text
Học Stack
   ↓
Buffer Overflow
   ↓
Đọc paper về Vulnerability Detection
   ↓
Thử tạo dataset nhỏ
   ↓
Chạy baseline
   ↓
Quan sát False Positive / False Negative
   ↓
Đặt câu hỏi:
"Có thể cải thiện detection bằng information nào?"
```

---

# 2. Starting Point — Tôi Đang Có Gì?

## Đã có

-  C/C++ programming
    
-  Data Structures & Algorithms cơ bản
    
-  Command Line
    
-  Bash
    
-  OS fundamentals
    
-  OS Internal đã học
    
-  Computer Network
    
-  Một số bài Digital Forensics
    
-  Một số bài Reverse Engineering
    
-  Đang học Operating Systems
    
-  Đang học System Programming
    
-  Đang học Database
    
-  DSA là môn phụ
    

## Cần đào sâu

-  Memory model
    
-  Process / Thread ở mức sâu
    
-  System Call
    
-  Virtual Memory
    
-  ELF
    
-  Assembly x86-64
    
-  Calling Convention
    
-  GDB / Debugging
    
-  Binary analysis
    
-  Memory corruption
    
-  Software vulnerability
    
-  Fuzzing
    
-  Program analysis
    
-  Static Analysis
    
-  Dynamic Analysis
    
-  Taint Analysis
    
-  Symbolic Execution
    
-  Research Methodology
    
-  Paper Reading
    
-  Experimental Design
    

## Chưa cần ưu tiên

-  Web Pentesting chuyên sâu
    
-  Blockchain chuyên sâu
    
-  Cloud Security
    
-  Deep Learning từ đầu
    
-  LLM engineering chuyên sâu
    

> [!note]  
> Những phần trên không phải không quan trọng.  
> Chỉ là trong sprint này chúng không phải bottleneck lớn nhất đối với mục tiêu xây profile Low-Level Security Research.

---

# 3. Research Direction Tạm Thời

## Primary Track

# Software Security / Vulnerability Research

Trục chính:

```text
C/C++
  ↓
Memory
  ↓
Binary
  ↓
Vulnerability
  ↓
Fuzzing
  ↓
Program Analysis
  ↓
Automated Vulnerability Detection
```

## Secondary Track

# Malware / Reverse Engineering

```text
Executable
  ↓
Static Analysis
  ↓
Dynamic Analysis
  ↓
Behavior
  ↓
Malware
  ↓
Detection / Classification / Analysis
```

## Future Expansion

Sau khi có nền:

```text
Low-Level Security
       +
ML / LLM
       ↓
LLM-assisted Reverse Engineering
LLM-assisted Vulnerability Detection
LLM-assisted Malware Analysis
Automated Security Analysis
```

> [!important]  
> Đây là **research direction để thử nghiệm**, chưa phải quyết định nghề nghiệp hay chuyên môn cuối cùng.

---

# 4. Nguyên Tắc Học

## Rule 1 — Theory Before Tool

Không học:

```text
GDB → gõ lệnh → copy command
```

Mà học:

```text
Debugger là gì?
Debugger quan sát cái gì?
Process state gồm gì?
Register là gì?
Memory address là gì?
Break ở đâu?
Sau đó mới học GDB.
```

---

## Rule 2 — Concept → Experiment

Mỗi kiến thức mới phải có:

```text
Concept
  ↓
Tiny Example
  ↓
Observe
  ↓
Explain
```

---

## Rule 3 — Không học passive

Sau mỗi topic phải trả lời:

1. Nó là gì?
    
2. Nó tồn tại để giải quyết vấn đề gì?
    
3. Nó hoạt động như thế nào?
    
4. Nó liên quan gì tới ATTT?
    
5. Có thể quan sát nó bằng cách nào?
    
6. Có thể biến nó thành research question nào?
    

---

# 5. Obsidian Knowledge Structure

```text
00-TEAMQ
│
├── 01-Roadmap
├── 02-Research-Notes
├── 03-Papers
├── 04-Experiments
├── 05-Labs
└── 06-Application
```

Knowledge:

```text
10-Low-Level
│
├── C
├── Memory
├── Process
├── Thread
├── Syscall
├── Virtual-Memory
├── Assembly
├── ELF
├── Calling-Convention
└── Debugging
```

Security:

```text
20-Security
│
├── Vulnerability
├── Memory-Corruption
├── Buffer-Overflow
├── Use-After-Free
├── Format-String
├── Fuzzing
├── Static-Analysis
├── Dynamic-Analysis
├── Taint-Analysis
└── Symbolic-Execution
```

Research:

```text
30-Research
│
├── Research-Question
├── Hypothesis
├── Baseline
├── Dataset
├── Metric
├── Experiment
├── Reproduction
├── Error-Analysis
└── Paper-Reading
```

---

# 6. Research Loop

Đây là workflow quan trọng nhất:

```text
                     ┌───────────────┐
                     │   QUESTION    │
                     └───────┬───────┘
                             ↓
                     ┌───────────────┐
                     │   BACKGROUND  │
                     └───────┬───────┘
                             ↓
                     ┌───────────────┐
                     │    PAPER      │
                     └───────┬───────┘
                             ↓
                     ┌───────────────┐
                     │   BASELINE    │
                     └───────┬───────┘
                             ↓
                     ┌───────────────┐
                     │  EXPERIMENT   │
                     └───────┬───────┘
                             ↓
                     ┌───────────────┐
                     │    RESULT     │
                     └───────┬───────┘
                             ↓
                     ┌───────────────┐
                     │   ANALYSIS    │
                     └───────┬───────┘
                             ↓
                     ┌───────────────┐
                     │  LIMITATION   │
                     └───────┬───────┘
                             ↓
                     ┌───────────────┐
                     │ NEW QUESTION  │
                     └───────┬───────┘
                             │
                             └──────────→ repeat
```

---

# 7. DAILY ROADMAP

# Day 0 — 30/09

## Research Orientation

### Depth

Review có chọn lọc:

- C/C++ memory
    
- Process
    
- Virtual Memory
    
- System Call
    
- Executable
    

Không học lại từ đầu.

### Research

Hiểu:

- Research khác Project như thế nào?
    
- Paper có cấu trúc gì?
    
- Abstract nói gì?
    
- Problem Statement là gì?
    
- Research Gap là gì?
    
- Contribution là gì?
    
- Experiment để làm gì?
    

### Output

-  Note: `Research Mindset`
    
-  Note: `How to Read a Security Paper`
    
-  Chọn 1 paper để đọc xuyên suốt sprint
    

---

# Day 1 — 01/10

# Computer Systems → Security

## Depth

Deep dive:

```text
Program
   ↓
Process
   ↓
Virtual Address Space
   ↓
Memory
   ↓
CPU
   ↓
System Call
   ↓
Kernel
```

Mục tiêu:

> Hiểu thật rõ chuyện gì xảy ra khi một chương trình C chạy.

### Research

Đọc một paper và xác định:

```text
Problem:
Existing approach:
Limitation:
Proposed approach:
Experiment:
Metric:
Result:
```

### Output

-  `Process.md`
    
-  `Virtual-Memory.md`
    
-  `System-Call.md`
    
-  Paper Summary #1
    

---

# Day 2 — 02/10

# Assembly / Binary / ELF

## Depth

```text
C Source
   ↓
Compiler
   ↓
Assembly
   ↓
Machine Code
   ↓
Object File
   ↓
Executable
   ↓
Process
```

Học:

- Register
    
- Instruction
    
- Stack
    
- Calling Convention
    
- Function Call
    
- Return
    
- ELF
    
- Section
    
- Symbol
    
- Dynamic Linking
    

### Research

Dùng một executable nhỏ để quan sát:

```text
Source
→ compile
→ inspect binary
→ disassemble
→ debug
```

### Output

-  `Assembly-Basics.md`
    
-  `Calling-Convention.md`
    
-  `ELF.md`
    
-  Mini Lab #1
    

---

# Day 3 — 03/10

# Memory Vulnerability

## Depth

Tập trung:

```text
Stack
Heap
Buffer
Pointer
Bounds
Memory Corruption
```

Sau đó:

```text
Buffer Overflow
Use-After-Free
Double Free
Format String
```

Không ưu tiên exploit phức tạp.

Mục tiêu là:

> Hiểu **tại sao vulnerability xảy ra**.

### Research

Đọc phần methodology của một vulnerability paper.

Tách:

```text
Input
↓
Program
↓
Detection
↓
Prediction
↓
Evaluation
```

### Output

-  `Memory-Corruption.md`
    
-  `Buffer-Overflow.md`
    
-  `Use-After-Free.md`
    
-  Vulnerability Lab #1
    

---

# Day 4 — 04/10

# Reverse Engineering → Program Behavior

## Depth

Kết nối kiến thức Reverse đã từng làm:

```text
Binary
 ↓
Disassembly
 ↓
Function
 ↓
Control Flow
 ↓
Data Flow
 ↓
Behavior
```

Học:

- Control Flow
    
- Function
    
- Call Graph
    
- Basic Block
    
- Control Flow Graph
    
- Static Analysis
    
- Dynamic Analysis
    

### Research

Đặt câu hỏi:

> Nếu con người có thể đọc binary để tìm behavior, có thể tự động hóa việc này thế nào?

Đây chính là cầu nối:

```text
Reverse Engineering
        ↓
Program Analysis
        ↓
Automated Security Analysis
```

### Output

-  `Static-vs-Dynamic-Analysis.md`
    
-  `Control-Flow-Graph.md`
    
-  Mini Lab #2
    

---

# Day 5 — 05/10

# Fuzzing

## Đây là một milestone quan trọng.

Hiểu:

```text
          Input
            ↓
         Program
            ↓
      Observe Crash
            ↓
       Interesting?
         ↙      ↘
       No       Yes
       ↓          ↓
   Continue     Analyze
```

Học:

- Fuzzing là gì?
    
- Mutation-based fuzzing
    
- Generation-based fuzzing
    
- Coverage-guided fuzzing
    
- Seed
    
- Corpus
    
- Mutation
    
- Coverage
    
- Crash
    
- Sanitizer
    

### Research

Đừng chỉ học “AFL++ dùng thế nào”.

Hỏi:

```text
Fuzzer hiện tại yếu ở đâu?
                         ↓
Có thể cải thiện mutation?
                         ↓
Có thể cải thiện seed selection?
                         ↓
Có thể cải thiện coverage?
                         ↓
Có thể dùng ML/LLM?
```

### Output

-  `Fuzzing.md`
    
-  `Coverage-Guided-Fuzzing.md`
    
-  Mini Fuzzing Experiment
    

---

# Day 6 — 06/10

# Program Analysis

## Depth

Bước tiếp theo sau fuzzing:

```text
Static Analysis
Dynamic Analysis
Taint Analysis
Symbolic Execution
```

Phải hiểu được:

### Static

```text
Program
 ↓
Analyze source/binary
 ↓
Không cần execute toàn bộ
```

### Dynamic

```text
Program
 ↓
Execute
 ↓
Observe behavior
```

### Taint

```text
Untrusted Input
      ↓
    Track
      ↓
 Sensitive Sink
```

### Symbolic Execution

```text
Concrete Input
      vs
Symbolic Input
```

### Research

Tìm mối quan hệ:

```text
Fuzzing
+
Static Analysis
+
Dynamic Analysis
+
Symbolic Execution
```

Từ đó bắt đầu thấy tại sao modern vulnerability research thường kết hợp nhiều kỹ thuật.

### Output

-  `Program-Analysis.md`
    
-  `Taint-Analysis.md`
    
-  `Symbolic-Execution.md`
    
-  Research Map #1
    

---

# Day 7 — 07/10

# PAPER DAY

Hôm nay giảm học kiến thức mới.

## Chọn 1 paper liên quan trực tiếp tới:

```text
Software Vulnerability
OR
Fuzzing
OR
Malware Analysis
```

Ưu tiên paper có liên hệ với hướng nghiên cứu của InSecLab.

### Đọc theo thứ tự

```text
Abstract
↓
Introduction
↓
Problem
↓
Related Work
↓
Methodology
↓
Experiment
↓
Result
↓
Limitation
```

Không cố hiểu từng câu.

Mục tiêu đầu tiên:

> Hiểu câu chuyện của paper.

### Output

Tạo:

`Paper-01.md`

Template:

```markdown
# Paper

## 1. Problem

## 2. Why is it difficult?

## 3. Existing Approaches

## 4. Limitation

## 5. Research Gap

## 6. Proposed Method

## 7. Experiment

## 8. Dataset

## 9. Metrics

## 10. Results

## 11. Limitations

## 12. My Understanding

## 13. Questions I Have

## 14. Ideas
```

---

# Day 8 — 08/10

# MINI RESEARCH

Đây là ngày chuyển từ:

> "Tôi học research"

sang:

> "Tôi đang làm một experiment."

## Mô hình

```text
Question
   ↓
Hypothesis
   ↓
Baseline
   ↓
Experiment
   ↓
Measurement
   ↓
Analysis
```

Ví dụ:

> Coverage có thay đổi khi thay đổi strategy chọn seed không?

Hoặc:

> Hai nhóm input mutation khác nhau tạo ra crash/coverage khác nhau như thế nào?

Hoặc đơn giản hơn:

> Một vulnerability detector cơ bản hoạt động như thế nào trên một tập chương trình nhỏ?

### Nguyên tắc

Không cần novel.

Không cần paper.

Không cần AI.

Không cần dataset khổng lồ.

Cần:

**Question → Experiment → Evidence.**

### Output

Repository:

```text
teamq-low-level-research/
│
├── README.md
├── notes/
├── src/
├── experiments/
├── results/
└── report/
```

---

# Day 9 — 09/10

# RESEARCH STORY + APPLICATION

## Xây câu chuyện cá nhân

Không nói:

> Tôi thích cybersecurity.

Mà:

```text
Tôi thích low-level systems
        ↓
Tôi thích hiểu program thực sự chạy thế nào
        ↓
Tôi từng tiếp xúc Reverse / Forensics
        ↓
Học OS + System Programming càng làm tôi hứng thú
        ↓
Tôi muốn đi sâu vào software security
        ↓
Tôi bắt đầu tìm hiểu vulnerability / fuzzing / program analysis
        ↓
Tôi nhận ra mình muốn học research một cách bài bản
        ↓
TeamQ là môi trường phù hợp để tôi tiếp tục điều đó
```

## CV

Chuẩn bị:

-  Education
    
-  Programming
    
-  Security
    
-  Projects
    
-  CTF / Labs
    
-  Research Interest
    
-  GitHub
    

## Letter

Phải trả lời được:

```text
Why research?
Why cybersecurity?
Why low-level?
Why TeamQ?
What have I done?
What do I want to learn?
What can I contribute?
```

---

# Day 10 — 10/10

# SUBMIT + RESEARCH INTERVIEW PREP

## Kiểm tra

### Knowledge

-  Process
    
-  Memory
    
-  Syscall
    
-  Assembly basics
    
-  ELF
    
-  Reverse
    
-  Vulnerability
    
-  Fuzzing
    
-  Program Analysis
    

### Research

Có thể giải thích:

-  Research Question
    
-  Research Gap
    
-  Baseline
    
-  Dataset
    
-  Experiment
    
-  Metric
    
-  Result
    
-  Limitation
    

### Personal Story

Có thể trả lời:

> “Tại sao em muốn nghiên cứu ATTT?”

> “Tại sao em thích low-level?”

> “Em đã từng làm gì?”

> “Paper nào gần đây em đọc?”

> “Trong paper đó em hiểu contribution là gì?”

> “Nếu cho em một bài toán chưa biết, em sẽ bắt đầu thế nào?”

### Final

-  CV
    
-  Letter
    
-  Transcript
    
-  GitHub
    
-  Application
    
-  Submit
    

---

# 8. Mỗi Ngày Chia Thời Gian Như Thế Nào?

Không cần học 10 tiếng.

Ưu tiên:

```text
              DAILY
                │
        ┌───────┴───────┐
        ↓               ↓
   DEPTH 60%       RESEARCH 40%
        │               │
        ↓               ↓
   Learn Concept     Read Paper
   Understand        Experiment
   Implement         Question
   Lab               Analyze
```

Ví dụ 4 giờ:

```text
2h15 → Deep Learning
1h15 → Research
0h30 → Obsidian / Review
```

---

# 9. Quy Tắc Tạo Obsidian Note

Mỗi topic mới:

```markdown
# Topic

## 1. Definition

## 2. Why?

## 3. Mental Model

## 4. Mechanism

## 5. Example

## 6. Low-Level View

## 7. Security Relevance

## 8. Research Relevance

## 9. Common Misconceptions

## 10. Summary

## 11. Self-Test

## 12. Related Notes
```

Đặc biệt phải có:

```markdown
## Related Notes

- [[...]]
- [[...]]
- [[...]]
```

Knowledge phải tạo thành graph.

---

# 10. Research Notebook

Mỗi experiment tạo một note:

```markdown
# Experiment XX

## Research Question

## Hypothesis

## Setup

## Dataset

## Baseline

## Method

## Metrics

## Results

## Observations

## Unexpected Results

## Limitations

## Conclusion

## Next Question
```

---

# 11. Definition of Done

Đến ngày 10/10, không dùng tiêu chí:

> "Tôi đã học xong Low-Level Security."

Tiêu chí là:

```text
I can understand a security problem.
            ↓
I can read a paper about it.
            ↓
I can understand its methodology.
            ↓
I can reproduce a small experiment.
            ↓
I can interpret the result.
            ↓
I can identify limitations.
            ↓
I can ask a reasonable next question.
```

Đây mới là mục tiêu của sprint.

---

# 12. Target Profile

Sau sprint, profile mong muốn:

```text
                 STUDENT
                    │
                    ↓
              C / C++ / DSA
                    │
                    ↓
         OS + System Programming
                    │
                    ↓
        Memory + Binary + Assembly
                    │
                    ↓
         Reverse / Debugging
                    │
                    ↓
       Software Security
                    │
             ┌──────┴──────┐
             ↓             ↓
          Fuzzing       Malware
             │             │
             └──────┬──────┘
                    ↓
             Program Analysis
                    │
                    ↓
             RESEARCH SKILLS
                    │
             ┌──────┴──────┐
             ↓             ↓
            Paper       Experiment
             │             │
             └──────┬──────┘
                    ↓
                 TEAMQ
```

---

# 13. Sau 10/10 — Không Dừng Lại

Nếu được vào TeamQ:

```text
Foundation
    ↓
Research Training
    ↓
Join Project
    ↓
Read Literature
    ↓
Implement Baseline
    ↓
Experiment
    ↓
Identify Gap
    ↓
Propose Improvement
    ↓
Evaluate
    ↓
Research Result
    ↓
Paper
```

Mục tiêu dài hạn:

> **Không chỉ trở thành người biết dùng tool bảo mật, mà trở thành người có thể hiểu một security problem ở tầng hệ thống, xây experiment để kiểm chứng một ý tưởng, và biến kết quả thành tri thức mới.**