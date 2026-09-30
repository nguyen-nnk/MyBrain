# DAY 0 — RESEARCH MINDSET & PAPER READING

> [!abstract]  
> Mục tiêu của Day 0:
> 
> - Phân biệt **Learning / Project / Research**
>     
> - Hiểu một nghiên cứu được hình thành như thế nào
>     
> - Biết các thành phần cơ bản của một research paper
>     
> - Biết cách đọc paper mà không bị ngợp
>     
> - Bắt đầu suy nghĩ theo hướng **Problem → Question → Evidence**
>     

---

# 1. Research là gì?

## 1.1. Cách hiểu đơn giản

Research là quá trình tìm hiểu một vấn đề một cách có hệ thống để tạo ra **evidence** giúp trả lời một câu hỏi mà ta chưa biết rõ.

Không nhất thiết research phải tạo ra một thứ hoàn toàn mới.

Một nghiên cứu có thể:

- Đề xuất phương pháp mới
    
- Cải thiện phương pháp cũ
    
- So sánh các phương pháp
    
- Phân tích một hiện tượng chưa được hiểu rõ
    
- Kiểm chứng một giả thuyết
    
- Tìm ra limitation của phương pháp hiện tại
    

### Mental Model

```text
Problem
   ↓
Question
   ↓
Hypothesis
   ↓
Method
   ↓
Experiment
   ↓
Evidence
   ↓
Conclusion
```

---

# 2. Project ≠ Research

## Project

Câu hỏi thường là:

> "Làm thế nào để xây dựng X?"

Ví dụ:

```text
Xây dựng malware detector.
```

Tiêu chí:

```text
Có chạy được không?
Có đủ chức năng không?
```

---

## Research

Câu hỏi chuyển thành:

> "Một phương pháp X có thực sự tốt hơn Y trong điều kiện Z hay không?"

Ví dụ:

```text
LLM có phát hiện vulnerability tốt hơn
một phương pháp static analysis baseline hay không?

Trong những loại source code nào?

Failure mode là gì?
```

Lúc này cần:

```text
Baseline
Dataset
Experiment
Metric
Comparison
Analysis
```

---

# 3. Một project có thể trở thành research như thế nào?

Ví dụ:

## Project

```text
Tạo một chương trình fuzzing.
```

Chỉ dừng ở:

```text
Input
↓
Fuzzer
↓
Program
↓
Crash
```

---

## Research

Đặt câu hỏi:

```text
Liệu chiến lược chọn seed A
có tạo coverage tốt hơn seed B không?
```

Bây giờ ta có:

```text
Research Question
        ↓
Hypothesis
        ↓
Strategy A / Strategy B
        ↓
Same Programs
        ↓
Experiment
        ↓
Coverage
        ↓
Statistical / Empirical Comparison
```

Đây là research. 
*(**CONTROLED EMPIRICAL EXPERIMENTATION**)*

---

# 4. Research Question

## 4.1. Research Question là gì?

Research Question (RQ) là câu hỏi trung tâm mà nghiên cứu muốn trả lời.

Một RQ tốt thường:

- Cụ thể
    
- Có thể kiểm chứng
    
- Có phạm vi rõ
    
- Có thể thu thập evidence
    

---

## 4.2. Ví dụ

### Không tốt

> "Làm sao để bảo mật tốt hơn?"

Quá rộng.

### Tốt hơn

> "Liệu coverage-guided fuzzing có cải thiện khả năng phát hiện crash so với random fuzzing không?"

Tốt vì có:

```text
Technique A
vs
Technique B
```

và có thể đo:

```text
Coverage
Crash
Time
```

---

# 5. Hypothesis

Hypothesis là giả thuyết mà ta muốn kiểm chứng.

Ví dụ:

```text
RQ:
Coverage-guided fuzzing có tốt hơn random fuzzing không?

Hypothesis:
Coverage-guided fuzzing sẽ đạt code coverage cao hơn
random fuzzing trong cùng một khoảng thời gian.
```

Ta chưa được phép nói:

> "Coverage-guided fuzzing tốt hơn."

vì **đó là conclusion**, không phải assumption ban đầu.

---

# 6. Baseline

Baseline là phương pháp chuẩn hoặc phương pháp đối chứng để so sánh.

Ví dụ:

```text
Proposed Method
        vs
Baseline
```

Không có baseline thì rất khó biết:

> "Phương pháp của mình thực sự tốt đến đâu?"

Ví dụ vulnerability detection:

```text
Baseline:
Static analyzer

Proposed:
LLM-based detector
```

Sau đó:

```text
Same Dataset
      ↓
Baseline
      ↓
Our Method
      ↓
Compare
```

---

# 7. Dataset

Dataset là dữ liệu được sử dụng để tiến hành experiment.

Ví dụ:

```text
Vulnerable Programs
Benign Programs
Malware Samples
Network Traffic
Threat Reports
Binary Files
```

Dataset cực kỳ quan trọng vì:

> Kết quả của nghiên cứu phụ thuộc rất nhiều vào dữ liệu được dùng để đánh giá.

Một detector đạt 95% trên dataset A **không tự động có nghĩa** nó đạt 95% trên mọi dữ liệu thực tế.

---

# 8. Metric

Metric là đại lượng dùng để đánh giá kết quả.

Ví dụ trong security/ML:

```text
Accuracy
Precision
Recall
F1-score
False Positive Rate
False Negative Rate
```

Trong fuzzing:

```text
Code Coverage
Unique Crashes
Execution Speed
Time to Crash
```

Trong malware analysis có thể gặp:

```text
Detection Rate
Classification Accuracy
TTP Coverage
MRR
```

---

# 9. Experiment

Experiment là cách ta thiết kế phép thử để trả lời Research Question.

Mental model:

```text
          RESEARCH QUESTION
                 ↓
              EXPERIMENT
                 ↓
       ┌─────────┴─────────┐
       ↓                   ↓
    CONTROL             VARIABLE
       ↓                   ↓
 Same Dataset       Method A/B
 Same Environment   Parameter X
 Same Time          Model Y
       ↓                   ↓
       └─────────┬─────────┘
                 ↓
              RESULT
                 ↓
              ANALYSIS
```

---

# 10. Result ≠ Conclusion

Đây là một điểm rất quan trọng.

Ví dụ experiment cho kết quả:

```text
Method A: F1 = 0.81
Method B: F1 = 0.85
```

Result:

> B đạt F1 = 0.85, A đạt F1 = 0.81.

Nhưng conclusion phải phân tích:

> Trong điều kiện experiment này, B có kết quả F1 cao hơn A.

Không được nhảy ngay thành:

> B luôn tốt hơn A.

---

# 11. Limitation

Mọi nghiên cứu nghiêm túc đều có limitation.

Ví dụ:

```text
Dataset nhỏ
↓
Chỉ test trên C/C++
↓
Chỉ dùng một loại compiler
↓
Chỉ thử trong Linux
↓
Chưa test real-world malware
```

Limitation không phải "điểm yếu cần giấu".

Nó là một phần bình thường của research.

Thậm chí limitation thường giúp tạo:

```text
Limitation
    ↓
New Research Question
```

---

# 12. Research Loop

Research không phải đường thẳng.

```text
Question
   ↓
Experiment
   ↓
Result
   ↓
Analysis
   ↓
Limitation
   ↓
New Question
   ↓
Experiment
   ↓
...
```

Đây là một vòng lặp.

---

# 13. Paper là gì?

Paper là cách researcher trình bày:

```text
Problem
+
Existing Knowledge
+
Research Gap
+
Method
+
Experiment
+
Evidence
+
Conclusion
```

Một paper không đơn giản là:

> "Tôi làm được một hệ thống."

Mà là:

> "Có một vấn đề X. Các phương pháp hiện tại có limitation Y. Chúng tôi đặt câu hỏi Z. Chúng tôi đề xuất/khảo sát A. Thí nghiệm cho thấy B trong các điều kiện C."

---

# 14. Anatomy của một Security Paper

Thông thường:

```text
Abstract
   ↓
Introduction
   ↓
Related Work
   ↓
Methodology
   ↓
Experimental Setup
   ↓
Results
   ↓
Discussion
   ↓
Conclusion
```

---

# 15. Abstract

Abstract trả lời rất nhanh:

```text
Problem?
Method?
Experiment?
Main Result?
```

Khi đọc abstract, chỉ cần tìm:

```text
WHAT IS THE PROBLEM?

WHAT DID THEY DO?

HOW DID THEY TEST IT?

WHAT DID THEY FIND?
```

---

# 16. Introduction

Introduction thường xây dựng câu chuyện:

```text
Context
  ↓
Problem
  ↓
Why Problem Matters
  ↓
Existing Approaches
  ↓
Their Limitations
  ↓
Research Gap
  ↓
Contribution
```

Đây là phần cực kỳ quan trọng.

---

# 17. Related Work

Tác giả cho biết:

> "Trước tôi, người khác đã làm gì?"

Ví dụ:

```text
Approach A
Approach B
Approach C
```

Sau đó:

```text
A thiếu X
B thiếu Y
C chưa giải quyết Z
```

Từ đó xuất hiện research gap.

---

# 18. Research Gap

Research Gap là khoảng trống trong hiểu biết hoặc trong phương pháp hiện tại mà nghiên cứu muốn giải quyết.

Ví dụ:

```text
Existing:
LLM can detect vulnerabilities.

But:
LLM may depend strongly on prompt.

Unknown:
How does auxiliary program information
affect detection and reasoning?
```

→ Đây chính là một Research Question có thể hình thành.

---

# 19. Contribution

Contribution trả lời:

> "Paper này đóng góp điều gì?"

Có thể là:

```text
New Algorithm
New Dataset
New Benchmark
New Framework
New Analysis
New Empirical Finding
New Evaluation
```

Một contribution không nhất thiết phải là:

> "Tạo ra một thuật toán hoàn toàn mới."

---

# 20. Cách đọc Paper của người mới

## KHÔNG đọc từ đầu đến cuối ngay.

Dùng 3 passes.

### Pass 1 — Story

Đọc:

```text
Title
Abstract
Introduction
Conclusion
```

Mục tiêu:

> Paper đang kể câu chuyện gì?

---

### Pass 2 — Mechanism

Đọc:

```text
Related Work
Method
Architecture
Algorithm
```

Mục tiêu:

> Họ thực sự làm gì?

---

### Pass 3 — Evidence

Đọc:

```text
Experiment
Dataset
Metrics
Results
Ablation
Limitations
```

Mục tiêu:

> Evidence có đủ thuyết phục không?

---

# 21. Researcher's Mindset

Khi nhìn một paper, đừng chỉ hỏi:

> "Paper này làm cái gì?"

Hãy hỏi:

```text
1. Problem là gì?

2. Tại sao problem khó?

3. Người khác đã làm gì?

4. Các phương pháp cũ thiếu gì?

5. Tác giả giải quyết khoảng trống nào?

6. Họ chứng minh như thế nào?

7. Experiment có công bằng không?

8. Có limitation gì?

9. Tôi có tin kết quả này không?

10. Nếu làm tiếp, tôi sẽ hỏi gì?
```

---

# 22. Quan trọng nhất: Tập nghi ngờ có cơ sở

Research không phải:

> "Paper nói thế thì đúng."

Mà là:

> "Evidence có đủ để support claim không?"

Ví dụ paper nói:

```text
Our method outperforms baseline.
```

Ta phải hỏi:

```text
Outperforms ở metric nào?

Trên dataset nào?

Bao nhiêu sample?

Baseline nào?

Parameter có công bằng không?

Có statistical significance không?

Có test trên dataset khác không?
```

Đây gọi là **critical thinking trong research**.

---

# 23. Ví dụ thực tế từ InSecLab

Một công trình của sinh viên InSecLab:

> "Leveraging LLMs to Support Malware Analysis from Structured and Semantic Binary Data"

Nghiên cứu này kết hợp:

```text
Malware Analysis
      +
Static Analysis
      +
Dynamic Analysis
      +
LLM
      +
RAG
      +
Threat Intelligence
      +
MITRE ATT&CK
```

Theo mô tả của InSecLab, framework được đánh giá trên hơn 600 mẫu malware có nhãn APT và dùng Coverage Rate (CR) cùng Mean Reciprocal Rank (MRR) để đánh giá.

Đây chính là một ví dụ rất đẹp cho roadmap của chúng ta:

```text
Reverse / Binary
       ↓
Malware Analysis
       ↓
Extract Behavior
       ↓
Represent Behavior
       ↓
LLM
       ↓
Research
       ↓
Experimental Evaluation
```

Điều đáng chú ý:

> Đây không phải "dùng ChatGPT để phân tích malware".

Đó là một **research pipeline**, trong đó LLM chỉ là một thành phần của hệ thống và kết quả được đem đi thực nghiệm, đo lường và so sánh.

---

# 24. Paper đầu tiên của chúng ta

## Paper 01

### Chủ đề

**Leveraging LLMs to Support Malware Analysis from Structured and Semantic Binary Data**

### Tại sao chọn paper này?

Vì nó giao nhau trực tiếp với:

```text
Low-Level
+
Reverse Engineering
+
Malware
+
Binary
+
Threat Intelligence
+
LLM
+
Research
```

và quan trọng hơn, công trình có sự tham gia của **sinh viên InSecLab**.

---

# 25. Nhưng hôm nay chưa cần đọc full paper

Day 0 chỉ cần xây mental model.

Ta đang có:

```text
Binary Malware
       ↓
Static Analysis ─────┐
                     │
Dynamic Analysis ────┤
                     ↓
              Structured /
              Semantic Data
                     ↓
                   LLM
                     ↓
              RAG + Threat
              Intelligence
                     ↓
              MITRE ATT&CK
                     ↓
              TTP Mapping
                     ↓
              APT Analysis
```

Trong Day 1+ ta sẽ lần lượt đào:

```text
Binary
 ↓
Static Analysis
 ↓
Dynamic Analysis
 ↓
Behavior
 ↓
TTP
 ↓
MITRE ATT&CK
 ↓
LLM/RAG
```

---

# 26. Today's Research Questions

Đừng tìm câu trả lời ngay.

Hãy giữ chúng trong đầu:

### Q1

Nếu malware là binary thì:

> Làm sao biến binary thành thông tin mà machine/LLM có thể hiểu?

### Q2

Static analysis và dynamic analysis khác nhau như thế nào?

### Q3

Tại sao cần cả hai?

### Q4

TTP là gì?

### Q5

MITRE ATT&CK có vai trò gì?

### Q6

LLM thực sự đóng vai trò gì?

### Q7

Nếu chỉ đưa raw binary cho LLM thì chuyện gì xảy ra?

### Q8

RAG thêm thông tin gì?

### Q9

Làm sao chứng minh framework tốt hơn LLM thông thường?

### Q10

Nếu experiment chưa tốt thì limitation nằm ở đâu?

---

# 27. DAY 0 — OUTPUT

Sau khi hoàn thành Day 0, phải có:

-  `Research-Mindset.md`
    
-  `How-to-Read-a-Paper.md`
    
-  `Research-Question.md`
    
-  `Research-Gap.md`
    
-  `Baseline.md`
    
-  `Experiment.md`
    
-  `Metric.md`
    
-  `Paper-01.md`
    

---

# 28. Self-Test

Không nhìn lại note.

### Câu 1

Project và Research khác nhau ở điểm cốt lõi nào?

### Câu 2

Research Question khác Hypothesis như thế nào?

### Câu 3

Baseline để làm gì?

### Câu 4

Tại sao một result không đồng nghĩa với conclusion?

### Câu 5

Research Gap xuất hiện ở đâu trong logic của một paper?

### Câu 6

Tại sao limitation lại có thể dẫn đến research question mới?

### Câu 7

Khi đọc một paper mới, ba thứ đầu tiên cần hiểu là gì?

### Câu 8

Nếu paper nói:

> "Our method achieves 95% accuracy."

Bạn cần hỏi tối thiểu những gì trước khi tin claim này?

---

# 29. Mental Model cuối Day 0

Hãy nhớ duy nhất sơ đồ này:

```text
                  RESEARCH
                     │
                     ↓
                  PROBLEM
                     │
                     ↓
                 QUESTION
                     │
                     ↓
                HYPOTHESIS
                     │
                     ↓
                  METHOD
                     │
                     ↓
                EXPERIMENT
                     │
                     ↓
                 EVIDENCE
                     │
                     ↓
                  RESULT
                     │
                     ↓
                 ANALYSIS
                     │
                     ↓
                LIMITATION
                     │
                     ↓
              NEW QUESTION
                     │
                     └──────→ RESEARCH LOOP
```

> [!tip]  
> Người mới thường hỏi:
> 
> **"Em cần học gì để làm research?"**
> 
> Người bắt đầu có tư duy research sẽ dần chuyển thành:
> 
> **"Có một vấn đề gì? Người ta đã biết gì? Điều gì chưa biết? Làm sao chứng minh?"**
> 
> Hôm nay chúng ta bắt đầu chuyển từ câu hỏi thứ nhất sang câu hỏi thứ hai.