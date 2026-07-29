---
tags: [ctf, web, draft]
date: {{date}}
author: YourName
---

# 🚩 [Tên Challenge]

## 1. Thông tin cơ bản
- **Nền tảng:** (Ví dụ: PicoCTF, Giải trường...)
- **Mảng:** Web Exploitation
- **Độ khó:** (Dễ / Trung bình / Khó)
- **Mục tiêu:** (Lấy được cờ trong /flag.txt, hoặc chạy được lệnh RCE)

## 2. Dò quét và Phân tích (Reconnaissance)
- Mô tả chức năng chính của giao diện web.
- Ghi lại các thư mục ẩn hoặc file nhạy cảm tìm được.
- Đánh giá các Header hoặc Cookie đáng chú ý.

> **Log lệnh đã dùng:**
> `curl -I http://target.com`
> `ffuf -w wordlist.txt -u http://target.com/FUZZ`

## 3. Xác định lỗ hổng (Vulnerability)
- Chỉ ra đoạn code hoặc chức năng gây ra lỗi.
- Giải thích nguyên nhân cốt lõi (Ví dụ: Hệ thống thiếu cơ chế lọc ký tự đặc biệt ở đầu vào).

## 4. Khai thác (Exploitation)
- Trình bày các bước xây dựng payload.
- Ghi lại cách gửi request (qua Burp Suite hoặc Terminal).
- Giải thích cách bypass bộ lọc (nếu có).

> **Payload / Script:**
> ```bash
> curl -X POST [http://target.com/login](http://target.com/login) -d "user=admin' OR 1=1--"
> ```

## 5. Kết quả (Flag)
- **Flag:** `CTF{...}`
- **Bài học rút ra:** (Ghi 1-2 dòng về cách phòng chống lỗi bảo mật này).