# Local Lab — G4br13l Attendance Authorization

Lab này chứa các artifact để tái hiện thử nghiệm phân quyền điểm danh bằng **dữ liệu giả trên môi trường local**.

## Files

| File | Purpose |
|---|---|
| `schema-local-prereqs.sql` | Bổ sung schema local mà source code hiện tại cần nhưng database thử nghiệm ban đầu còn thiếu. Chạy một lần nếu chưa có các bảng/cột này. |
| `seed.sql` | Tạo lại hai Teacher, hai lớp, hai Thiếu nhi và dữ liệu điểm danh giả có tiền tố `HQ261009`. |
| `test_attendance_access.py` | Chạy ba ca kiểm thử trước/sau bản sửa và trả exit code khác 0 nếu kết quả không đúng kỳ vọng. |
| `attendance-access-control.diff` | Diff của bản sửa local đã thử nghiệm. Dùng để review, không phải bằng chứng đã triển khai. |

## Prerequisites

- Chạy các lệnh trong môi trường local, **không chạy trên production**.
- MySQL container tên `gabriel-mysql` đang chạy.
- Database thử nghiệm tên `gabriel_dev`.
- Source code Gabriel có môi trường Python hoạt động tại thư mục riêng, ví dụ `/path/to/GabrielLab`.
- Các bảng lõi (`user`, `grade`, `course`, `timetable`, `attendance`) đã được tạo từ schema/migrations của project.

## 1. Prepare local schema

Một lần trước khi seed dữ liệu, kiểm tra database đã có những thành phần sau chưa:

- `course.shift_id`
- bảng `shift`
- bảng `users_courses`
- `user.avatar_md` và `user.avatar_lg`

Nếu đã có đủ, bỏ qua bước schema. Nếu thiếu, từ thư mục gốc của repo `MyBrain`, copy file vào MySQL container:

```bash
docker cp GABRIEL/lab/schema-local-prereqs.sql \
  gabriel-mysql:/tmp/g4br13l-schema-local-prereqs.sql
```

Sau đó chạy trong MySQL client local (nhập mật khẩu khi được hỏi):

```bash
docker exec -it gabriel-mysql mysql -u gabriel -p gabriel_dev
```

Tại dấu nhắc `mysql>`:

```sql
source /tmp/g4br13l-schema-local-prereqs.sql;
```

**Lưu ý:** Đây là điều chỉnh schema để phục vụ thí nghiệm local do schema hiện có không khớp hoàn toàn với các truy vấn trong source. Không xem file này là migration chính thức của dự án. Không chạy lặp lại các lệnh `ALTER TABLE` sau khi cột đã tồn tại.

## 2. Seed fake data

Từ thư mục gốc của repo `MyBrain`:

```bash
docker cp GABRIEL/lab/seed.sql gabriel-mysql:/tmp/g4br13l-seed.sql
docker exec -it gabriel-mysql mysql -u gabriel -p gabriel_dev
```

Tại dấu nhắc `mysql>`:

```sql
source /tmp/g4br13l-seed.sql;
```

Script seed chỉ xóa và tạo lại các bản ghi mang mã thử nghiệm `HQ261009...` và grade `HQ261009G`. Không dùng mã này cho dữ liệu thật.

## 3. Run the test script

Mở terminal tại **thư mục gốc của source code Gabriel**, nơi có `app.py`. Thay đường dẫn bên dưới bằng đường dẫn thật đến repo `MyBrain`:

```bash
PYTHONPATH="$PWD" python /path/to/MyBrain/GABRIEL/lab/test_attendance_access.py
```

Script tạo phiên đăng nhập giả lập bằng Flask test client. Nó không kiểm tra quy trình login thật, database account hay Casdoor.

Expected result khi bản sửa đang được áp dụng:

| Test case | Expected HTTP |
|---|---:|
| Teacher A → Class A | `200` |
| Teacher A → Class B | `403` |
| Teacher B → Class B | `200` |

Script sẽ báo PASS nếu cả status code và mã Thiếu nhi trả về khớp kỳ vọng; nếu không, script báo FAIL và kết thúc với exit code khác 0.

## Scope and limitations

- Toàn bộ dữ liệu trong lab là dữ liệu giả.
- Kết quả trước sửa được ghi lại trong WriteUp/Lab Notebook; khi chạy script trên source đã vá, kết quả kỳ vọng là `200 / 403 / 200`.
- Chính sách phân quyền thực tế vẫn cần Team Dev xác nhận.
- Chưa kiểm tra ảnh hưởng của cache khi phân công bị thay đổi hoặc thu hồi.
- Chưa xác minh production, chưa triển khai bản sửa và chưa có Pull Request.
- Không chạy thử nghiệm hoặc tự động hóa thu thập dữ liệu trên production.
