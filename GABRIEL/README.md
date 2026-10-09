# G4br13l — Security Case Study

> **From a commented-out decorator to a local authorization investigation.**

G4br13l là project tự học và điều tra bảo mật dựa trên mã nguồn của website Gabriel. Tôi bắt đầu từ sự tò mò khi thấy `@permission` bị comment out, sau đó lần theo luồng xử lý để tìm hiểu sự khác biệt giữa Authentication và Authorization.

Trọng tâm của case study này là kiểm tra quyền đọc điểm danh giữa các lớp: đặt giả thuyết, tái hiện bằng dữ liệu giả trên môi trường local, thử một bản sửa nhỏ và kiểm thử lại.

## Project status

| Hạng mục | Trạng thái |
|---|---|
| Điều tra route điểm danh | Đã thực hiện trên source code |
| Thí nghiệm với dữ liệu giả | Đã tái hiện trên local |
| Bản sửa kiểm tra phân công lớp | Đã thử trên local |
| Ba ca kiểm thử trước/sau | Đã chạy |
| Xác nhận chính sách nghiệp vụ với Team Dev | Còn cần xác nhận |
| Kiểm tra cache khi thu hồi phân công | Chưa thực hiện |
| Production deployment / Pull request | Chưa thực hiện |

**Lưu ý:** Kết quả hiện tại là bằng chứng từ môi trường local với dữ liệu giả. Chưa thể kết luận production có cùng hành vi hoặc tuyên bố lỗ hổng production đã được xác nhận.

## Start here

### 1. Security WriteUp

**[Project_G4br13l.md](./Project_G4br13l.md)**

Bản tường thuật ngắn gọn theo luồng:

- Quan sát `@permission` bị comment out.
- Kiểm tra giả thuyết ban đầu về truy cập thông tin người dùng (H1).
- Chuyển sang giả thuyết truy cập điểm danh chéo lớp (H2).
- Đề xuất bản sửa, kiểm thử lại và xác định những việc cần Team Dev review.

### 2. Lab Notebook

**[G4br13l_Investigation.md](./G4br13l_Investigation.md)**

Các chi tiết dùng để theo dõi và tái hiện thí nghiệm:

- Kiểm tra MySQL và backend local.
- SQL tạo hai lớp, hai Teacher, hai Thiếu nhi và dữ liệu điểm danh giả.
- Script Flask test client.
- Kết quả trước/sau bản sửa.
- Lệnh kiểm tra thay đổi bằng `git diff`.

### 3. Standalone demo lab

**[Open lab/](./lab/)** — mô hình Flask + SQLite độc lập, dùng dữ liệu giả để minh họa hành vi trước/sau khi kiểm tra phân công. Không cần source Gabriel hoặc MySQL.

- [Lab instructions](./lab/README.md)
- [Demo application](./lab/demo_app.py)
- [SQLite schema and fake data](./lab/seed.sql)
- [Before/after test script](./lab/test_attendance_access.py)
- [Dependencies](./lab/requirements.txt)

**Lưu ý:** Đây là mô hình giáo dục độc lập, không phải bản sao của ứng dụng Gabriel. Source-specific patch và schema prerequisite được giữ riêng trong khu vực review nội bộ.

## Finding under investigation

Endpoint được kiểm tra:

```http
GET /v1/courses/<code>/attendances
```

Trong thử nghiệm local trước khi sửa, Teacher A nhận được dữ liệu điểm danh lớp B dù dữ liệu giả chỉ phân công A vào lớp A. Điều này gợi ý rằng route cần kiểm tra quyền truy cập trên lớp được yêu cầu, thay vì chỉ dựa vào phiên đã xác thực.

### Test results

| Test case | Before patch | After patch |
|---|---:|---:|
| Teacher A → Class A | `200 OK` | `200 OK` |
| Teacher A → Class B | `200 OK` | `403 Forbidden` |
| Teacher B → Class B | `200 OK` | `200 OK` |

Bản sửa thử nghiệm dùng `getUserCourses()` để kiểm tra người dùng có được phân công vào lớp đang yêu cầu với vai trò `teacher` hoặc `assistant`, và phân công chưa bị đánh dấu bỏ hay không.

Đây là kết quả theo **quy tắc phân quyền đang thử nghiệm**; quy tắc nghiệp vụ cần được Team Dev xác nhận trước khi đề xuất đưa vào nhánh chính.

## What I learned

- Authentication xác định người dùng là ai; Authorization quyết định người đó được truy cập tài nguyên nào.
- Một request thành công không tự nó chứng minh quyền truy cập là phù hợp.
- Điều tra bảo mật cần có giả thuyết, dữ liệu thử nghiệm có kiểm soát, kết quả có thể kiểm tra và giới hạn được ghi rõ.
- Bản sửa cần được kiểm thử cả trường hợp được phép và trường hợp bị từ chối.

## Next steps

1. Xin Team Dev xác nhận chính sách quyền xem điểm danh giữa các lớp.
2. Kiểm tra hành vi cache khi phân công lớp thay đổi hoặc bị thu hồi.
3. Chạy lab độc lập từ một môi trường Python sạch, rồi xác nhận chính sách nghiệp vụ và rà soát cache.
4. Chỉ cân nhắc PR sau khi các điểm trên được xác nhận.

## Scope and safety

- Thí nghiệm mô tả ở đây dùng dữ liệu giả trên môi trường local.
- Phiên đăng nhập trong Flask test client được tạo trực tiếp để mô phỏng trạng thái đã xác thực; quy trình đăng nhập thật chưa được kiểm thử.
- Không chạy tự động hóa thu thập dữ liệu trên production.
- Bản sửa chưa được triển khai và chưa có Pull Request.
- Trước khi công khai bất kỳ artifact nào, cần rà soát quyền chia sẻ, cấu hình, credentials, logs và thông tin nhạy cảm.

---

*Student-led security case study — investigation, local reproduction, proposed fix, and regression testing.*
