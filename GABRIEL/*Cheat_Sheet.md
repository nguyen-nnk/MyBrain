# Gabriel Lab — Up / Down Cheat Sheet

> Mục tiêu: bật / tắt môi trường Gabriel local mà **không xóa source code hoặc database**.

---

## 1. Vào Gabriel Lab

```bash
cd ~/GabrielLab
```

Kiểm tra branch:

```bash
git branch --show-current
```

Hiện tại cần ở:

```text
20-xuat-phieu-xac-nhan-hoc-giao-ly-cho-thieu-nhi
```

---

# UP — Khởi động Lab

## 2. Bật MySQL

```bash
docker start gabriel-mysql
```

Kiểm tra:

```bash
docker ps
```

Kiểm tra MySQL đã sẵn sàng:

```bash
docker exec gabriel-mysql mysqladmin -u gabriel -pgabriel ping
``` 

Kết quả mong muốn:

```text
mysqld is alive
```

---

## 3. Activate Python environment

```bash
source .venv/bin/activate
```

Kiểm tra:

```bash
python --version
```

Kết quả:

```text
Python 3.12.15
```

---

## 4. Chạy Gabriel backend

```bash
python app.py
```

Backend sẽ listen:

```text
http://127.0.0.1:9001
```

Giữ terminal này chạy.

---

## 5. Test backend

Mở terminal thứ hai:

```bash
cd ~/GabrielLab
```

Test:

```bash
curl -i http://127.0.0.1:9001/api/guest
```

Kết quả hiện tại:

```http
HTTP/1.1 200 OK
```

và:

```json
{
  "code": 200,
  "status": "ok"
}
```

---

# DOWN — Tắt Lab

## 6. Tắt Gabriel backend

Trong terminal đang chạy:

```text
python app.py
```

nhấn:

```text
Ctrl + C
```

→ Dừng Python process.

---

## 7. Tắt MySQL

```bash
docker stop gabriel-mysql
```

→ Container dừng nhưng **database vẫn còn**.

---

## 8. Thoát Python environment

```bash
deactivate
```

→ Chỉ thoát `.venv`, không xóa `.venv`.

---

# 9. Kiểm tra trạng thái

Kiểm tra container:

```bash
docker ps
```

Nếu MySQL đã tắt thì `gabriel-mysql` không xuất hiện.

Kiểm tra source:

```bash
ls
```

Các thứ vẫn phải còn:

```text
app.py
server/
web/
migrations/
.venv/
.env
.cert
```

---

# 10. Lần sau UP lại

```bash
cd ~/GabrielLab
docker start gabriel-mysql
source .venv/bin/activate
python app.py
```

Terminal thứ hai:

```bash
curl -i http://127.0.0.1:9001/api/guest
```

---

# 11. QUAN TRỌNG — Không dùng các lệnh này khi chỉ muốn DOWN

```bash
docker rm gabriel-mysql
```

→ Xóa container.

```bash
docker volume rm gabriel-mysql-data
```

→ Có thể làm mất database.

```bash
rm -rf .venv
```

→ Xóa Python environment.

```bash
rm -rf ~/GabrielLab
```

→ Xóa working copy Gabriel.

```bash
docker compose down -v
```

→ Có thể xóa volumes của Compose.

> **DOWN bình thường chỉ cần:**

```bash
Ctrl + C
docker stop gabriel-mysql
deactivate
```

---

# 12. Mental Model

```text
GabrielLab/
    │
    ├── Source code       ← giữ nguyên
    ├── .venv              ← giữ nguyên
    ├── .env               ← giữ nguyên
    └── .cert              ← giữ nguyên

Docker
    │
    └── gabriel-mysql
            │
            └── volume: gabriel-mysql-data
                    └── Database
```

**Stop ≠ Delete**

```text
docker stop
    ↓
container tắt
    ↓
data vẫn còn
```

```text
docker rm / volume rm
    ↓
xóa tài nguyên
    ↓
có nguy cơ mất dữ liệu
```