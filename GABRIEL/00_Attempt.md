# 02 — First Run: Chạm được vào Gabriel

> [!info] Milestone  
> **Mục tiêu lần này:** Không chỉ nhìn source, mà thật sự khởi động Gabriel và gửi request đầu tiên vào backend.

Sau khi có repository local, bước tiếp theo của tôi khá rõ:

> **Chạy thử nó.**

Tôi muốn biến Gabriel từ:

```text
source code trên GitHub
```

thành:

```text
một hệ thống thật đang chạy trên máy
```

---

## 1. Bắt đầu từ Backend

Trong README, Gabriel yêu cầu:

```text
Python 3.12
pip
```

Phần backend có flow:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python app.py
```

Tôi thực hiện lần lượt.

---

## 2. Tạo môi trường Python riêng

Đầu tiên:

```bash
python -m venv .venv
```

Lệnh này tạo một Python virtual environment riêng cho Gabriel.

Ý tưởng khá quen thuộc:

```text
Mac / Host Python
        │
        └── Gabriel
              │
              └── .venv
```

Thay vì cài dependency của Gabriel trực tiếp vào Python hệ thống, project có một environment riêng.

Sau đó activate:

```bash
source .venv/bin/activate
```

Từ đây, các package tôi cài sẽ nằm trong environment của Gabriel.

---

## 3. Cài dependencies

Tiếp theo:

```bash
pip install -r requirements.txt
```

Ở bước này tôi chưa cần cố nhớ toàn bộ package.

Điều tôi quan tâm trước mắt chỉ là:

> **Gabriel cần những thành phần gì để backend có thể chạy?**

`requirements.txt` chính là một trong những file đầu tiên cho tôi manh mối về stack phía backend.

Tôi sẽ quay lại nó khi cần.

---

## 4. Tạo `.env`

README hướng dẫn:

```bash
cp .env.example .env
```

Điều này lập tức khiến tôi chú ý.

Gabriel có:

```text
.env.example
```

→ nghĩa là backend có một nhóm configuration/environment variables cần thiết khi chạy.

Flow lúc này có thể hình dung:

```text
.env.example
      │
      │ copy
      ▼
    .env
      │
      ▼
   Gabriel
```

Nhưng ở thời điểm này tôi chưa tự suy đoán `.env` chứa gì.

Tôi cần nhìn source để biết:

```text
environment variable nào?
dùng vào đâu?
có secret không?
database config?
port?
hay các service khác?
```

Đây cũng là một security surface mà tôi sẽ để ý về sau.

---

# 5. Chạy Gabriel

Sau khi chuẩn bị environment:

```bash
python app.py
```

Đây là một mốc quan trọng.

Lúc trước:

```text
Git repository
```

Bây giờ:

```text
Git repository
      ↓
Python process
      ↓
Gabriel backend
```

Và nếu backend khởi động thành công, tôi bắt đầu có một **process thật** chạy trên máy.

Đây chính là chỗ low-level bắt đầu nối vào project.

---

## 6. Nhìn từ góc độ hệ điều hành

Ở mức web:

```text
Gabriel Backend
```

Nhưng ở mức OS:

```text
python app.py
      ↓
   Process
      ↓
    Socket
      ↓
    Port
```

README cho biết backend sử dụng:

```text
localhost:9001
```

và endpoint health/status là:

```text
http://localhost:9001/manage/status
```

Vậy nên tôi đã có một câu hỏi low-level rất cơ bản:

> **Gabriel đang có process nào listen trên port 9001?**

Tôi chưa cần đào ngay vào syscall hay kernel.

Chỉ cần nhận ra:

```text
9001
```

không phải một con số ngẫu nhiên.

Đó là nơi mà một network service đang chờ request.

---

# 7. Request đầu tiên: `curl`

Thay vì mở browser trước, tôi muốn chủ động gửi một HTTP request từ terminal.

Tôi dùng:

```bash
curl http://localhost:9001/manage/status
```

Flow lúc này đã trở nên rất cụ thể:

```text
curl
 │
 │ HTTP request
 ▼
localhost:9001
 │
 ▼
Gabriel backend
 │
 ▼
/manage/status
 │
 ▼
HTTP response
```

Đây là lần đầu tôi thực sự **chạm vào Gabriel từ bên ngoài process**.

---

## 8. Health check

README cho biết endpoint này trả về dạng:

```json
{
    "code": 200,
    "message": "Success",
    "status": "ok"
}
```

Nếu tôi nhận được response tương ứng, có nghĩa là ít nhất flow cơ bản đã hoạt động:

```text
curl
  ↓
TCP connection
  ↓
HTTP request
  ↓
Gabriel
  ↓
route /manage/status
  ↓
HTTP response
  ↓
curl
```

Từ đây Gabriel không còn chỉ là source code để đọc.

> **Tôi đã có một service thật để quan sát.**

---

# 9. 🤖 AI Insight — Đây mới là điểm thú vị

Lúc đầu tôi có thể nhìn Gabriel như một **web application**.

Nhưng chỉ với một lệnh:

```bash
curl http://localhost:9001/manage/status
```

tôi đã có thể nhìn nó qua nhiều lớp:

```text
Application
    ↓
HTTP
    ↓
TCP
    ↓
Socket
    ↓
Process
    ↓
OS
```

Và đây chính là cách tôi muốn học Gabriel.

Không tách:

```text
Web
OS
Network
Security
Low-level
```

thành những thứ hoàn toàn riêng biệt.

Mà lấy **một flow thực tế** rồi đi xuyên qua từng layer.

---

# 10. Observation / Hypothesis / Unknown

### ✅ Observation

Tôi đã đi từ repository đến một backend có thể chạy locally.

Endpoint health check được README xác định là:

```text
http://localhost:9001/manage/status
```

Request có thể gửi trực tiếp bằng:

```bash
curl http://localhost:9001/manage/status
```

### 💭 Hypothesis

Một architecture ban đầu tôi có thể hình dung:

```text
curl / Browser
       │
       ▼
 Gabriel Backend
       │
       ├── application logic
       ├── database
       └── filesystem / other services
```

Nhưng tôi vẫn chưa biết chính xác bên trong được tổ chức thế nào.

### ❓ Unknown

Tôi vẫn cần tìm:

```text
- app.py khởi tạo cái gì?
- framework backend là gì?
- route /manage/status nằm ở đâu?
- request đi qua những layer nào?
- database connection được tạo ở đâu?
- authentication nằm ở đâu?
- authorization nằm ở đâu?
```

Và đặc biệt:

> **User A có thể truy cập object của User B hay không?**

Câu hỏi security từ note trước vẫn còn nguyên.

---

# 11. Mốc hiện tại

Tôi có thể đánh dấu quá trình hiện tại như sau:

```text
[✓] Clone repository
[✓] Mirror sang GitHub cá nhân
[✓] Tạo Python environment
[✓] Cài dependencies
[✓] Chuẩn bị .env
[✓] Start backend
[✓] Gửi request bằng curl
[?] Trace request bên trong Gabriel
[?] Tìm database
[?] Tìm authentication / authorization
[?] Kiểm tra object-level access control
```

Điều quan trọng nhất:

> **Tôi đã chuyển từ “đọc một project” sang “đang điều tra một hệ thống đang chạy”.**

Và từ đây, mỗi câu hỏi security sẽ có thể đi theo cùng một flow:

```text
Question
   ↓
Hypothesis
   ↓
Source
   ↓
Running system
   ↓
Experiment
   ↓
Evidence
   ↓
Conclusion
```

Đây cũng chính là cách tôi muốn bắt đầu hình thành tư duy research.