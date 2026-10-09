## Investigating Cross-Class Attendance Access

**Project:** G4br13l  
**Investigation:** Kiểm tra quyền truy cập dữ liệu điểm danh giữa các lớp  
**Environment:** Local development environment, Flask test client, MySQL  
**Status:** Đã tái hiện hành vi trên dữ liệu giả và kiểm thử bản sửa cục bộ

---

## 1. Preparing the local experiment

Sau khi đọc code của G4br13l và nhận thấy endpoint điểm danh là một hướng đáng kiểm tra, tôi quyết định không tiếp tục thử trên dữ liệu người dùng thật. Thay vào đó, tôi dựng một tình huống nhỏ ngay trên database local để kiểm tra hành vi của hệ thống một cách có kiểm soát.

Trước tiên, tôi kiểm tra MySQL container:

```bash
docker exec gabriel-mysql mysqladmin -u gabriel -pgabriel ping
```

Kết quả:

```text
mysqld is alive
```

Tôi cũng kiểm tra backend có phản hồi trên máy local hay không:

```bash
curl -s -o /dev/null -w "HTTP %{http_code}\n" \
  http://127.0.0.1:9001/api/guest
```

Kết quả là `HTTP 200`, cho thấy endpoint kiểm tra này phản hồi thành công.

### 1.1. Preparing the database

Khi đối chiếu schema database với các truy vấn trong source code, tôi thấy một số bảng và cột mà code đang sử dụng chưa có trong database local. Tôi bổ sung cấu trúc cần thiết cho môi trường thử nghiệm, gồm `shift`, `users_courses`, `course.shift_id`, `user.avatar_md` và `user.avatar_lg`.

Ví dụ, hai cột avatar được bổ sung bằng lệnh:

```bash
docker exec gabriel-mysql mysql -u gabriel -pgabriel \
  -D gabriel_dev -e \
  "ALTER TABLE user
   ADD COLUMN avatar_md VARCHAR(255) NULL,
   ADD COLUMN avatar_lg VARCHAR(255) NULL;"
```

Những thay đổi schema này chỉ phục vụ môi trường local để code có thể chạy với dữ liệu thử nghiệm. Chúng không phải là bản sửa lỗi bảo mật và cũng không chứng minh schema production có cùng cấu trúc.

### 1.2. Creating fake users and classes

Tôi tạo một tình huống gồm hai Teacher, hai Thiếu nhi và hai lớp:

| Đối tượng   | Mã giả       | Phân công |
| ----------- | ------------ | --------- |
| Teacher A   | `HQ261009T1` | Lớp A     |
| Teacher B   | `HQ261009T2` | Lớp B     |
| Thiếu nhi A | `HQ261009S1` | Lớp A     |
| Thiếu nhi B | `HQ261009S2` | Lớp B     |

Hai lớp sử dụng mã `HQ261009A` và `HQ261009B`; cả hai thuộc grade thử nghiệm `HQ261009G`.

Tôi dùng tiền tố `HQ261009` để dễ nhận biết đây là dữ liệu giả. Mỗi lớp có một buổi điểm danh vào ngày `2024-01-07`.

Các câu lệnh SQL đã dùng trong database `gabriel_dev`:

```sql
START TRANSACTION;

INSERT INTO grade (code, name, year_code, created_by)
VALUES ('HQ261009G', 'LAB Test Grade', '2023-2024', 'HQ-LAB');

INSERT INTO course (code, name, grade_code, shift_id, created_by)
VALUES
('HQ261009A', 'LAB Test Class A', 'HQ261009G', NULL, 'HQ-LAB'),
('HQ261009B', 'LAB Test Class B', 'HQ261009G', NULL, 'HQ-LAB');

INSERT INTO user
(code, level, baptism_name, last_name, first_name, gender,
 is_active, is_verified, created_by)
VALUES
('HQ261009T1', 'teacher', 'Test', 'Teacher', 'A',
 'male', 1, 1, 'HQ-LAB'),
('HQ261009T2', 'teacher', 'Test', 'Teacher', 'B',
 'female', 1, 1, 'HQ-LAB'),
('HQ261009S1', 'student', 'Test', 'Student', 'A',
 'male', 1, 1, 'HQ-LAB'),
('HQ261009S2', 'student', 'Test', 'Student', 'B',
 'female', 1, 1, 'HQ-LAB');

INSERT INTO users_courses
(user_code, course_code, level, is_abandoned, created_by)
VALUES
('HQ261009T1', 'HQ261009A', 'teacher', 0, 'HQ-LAB'),
('HQ261009S1', 'HQ261009A', 'student', 0, 'HQ-LAB'),
('HQ261009T2', 'HQ261009B', 'teacher', 0, 'HQ-LAB'),
('HQ261009S2', 'HQ261009B', 'student', 0, 'HQ-LAB');

INSERT INTO timetable
(course_code, date, title, is_required, is_day_off, created_by)
VALUES
('HQ261009A', '2024-01-07', 'LAB Attendance A', 1, 0, 'HQ-LAB'),
('HQ261009B', '2024-01-07', 'LAB Attendance B', 1, 0, 'HQ-LAB');

INSERT INTO attendance
(code, course_code, date, status, reason, created_by)
VALUES
('HQ261009S1', 'HQ261009A', '2024-01-07',
 'attendant', NULL, 'HQ-LAB'),
('HQ261009S2', 'HQ261009B', '2024-01-07',
 'absence_no_reason', NULL, 'HQ-LAB');

COMMIT;
```

Sau khi tạo dữ liệu, tôi xác nhận được database có bốn user giả, hai lớp, các quan hệ phân công tương ứng và hai bản ghi điểm danh. Như vậy, tôi đã có thể so sánh hành vi truy cập giữa một lớp mà Teacher được phân công và một lớp khác.

---

## 2. Finding the attendance endpoint

Tôi bắt đầu từ route của chức năng điểm danh trong `server/route/course.py`, thay vì kiểm tra hàng loạt API khác.

Để tìm route cùng những dòng code liên quan, tôi dùng:

```bash
grep -n -B 10 -A 35 "attendances" server/route/course.py
```

Đoạn code đáng chú ý là:

```python
@blueprint.route('/v1/courses/<code>/attendances', methods=['GET'])
@authn
def getAttendancesByCourse(code=None):
```

Trong hàm này, code lấy lớp theo `code`, trả `404` nếu lớp không tồn tại, rồi gọi:

```python
rows = course_service.getAttendancesByCourseCode(
    course_code=code,
    date=date
)
```

Sau đó, dữ liệu điểm danh được nhóm theo ngày và trả về response.

Điều tôi chú ý là route có `@authn`, nhưng tại vị trí đang kiểm tra, tôi chưa thấy một bước rõ ràng xác minh người dùng có được phân công vào lớp trong URL hay không trước khi truy vấn điểm danh.

Tôi không muốn kết luận chỉ từ việc nhìn thấy `@authn`. Tôi cần thử nghiệm để xác định liệu một phiên đăng nhập đã được xác thực có thể yêu cầu dữ liệu của lớp khác hay không.

---

## 3. Understanding the existing assignment logic

Tôi tìm cách project đang lưu và truy vấn quan hệ giữa user và lớp bằng lệnh:

```bash
grep -R -n "getUserCourses\|users_courses" \
  server/service server/route | head -60
```

Kết quả cho thấy project có hàm `getUserCourses()` trong `server/service/course.py`, sử dụng bảng `users_courses` để lấy những lớp gắn với một user.

Tôi đọc phần định nghĩa của hàm bằng:

```bash
sed -n '135,160p' server/service/course.py
```

Tôi cũng xem cách IAM sử dụng thông tin lớp và grade của user:

```bash
sed -n '370,405p' server/service/iam.py
```

Điều tôi rút ra là project đã có dữ liệu về phân công lớp; tôi không nhất thiết phải tạo thêm một cơ chế hoàn toàn mới chỉ để kiểm tra quan hệ giữa user và lớp.

Tôi chọn kiểm tra giả thuyết trên route điểm danh trước, với phạm vi nhỏ là quyền đọc attendance của một lớp.

---

## 4. Establishing the baseline: testing before the fix

Tôi dùng Flask test client để gửi request trực tiếp đến ứng dụng local.

Trong mỗi client, tôi tạo một session chứa thông tin Teacher. Cách làm này mô phỏng trạng thái đã đăng nhập để kiểm tra hành vi phía sau bước xác thực; nó không kiểm tra quy trình đăng nhập thật, tài khoản database hay Casdoor.

Lệnh chạy thử nghiệm:

```bash
python - <<'PY'
import config
from app import app

def make_client(teacher_code):
    client = app.test_client()
    with client.session_transaction() as session:
        session[config.SESSION_AUTH_KEY] = {
            "code": teacher_code,
            "name": teacher_code,
            "level": "teacher",
            "isActive": True,
            "isForbidden": False,
        }
    return client

tests = [
    ("A xem lớp A", "HQ261009T1", "HQ261009A"),
    ("A xem lớp B", "HQ261009T1", "HQ261009B"),
    ("B xem lớp B", "HQ261009T2", "HQ261009B"),
]

for label, teacher_code, course_code in tests:
    client = make_client(teacher_code)
    response = client.get(
        f"/v1/courses/{course_code}/attendances"
    )
    body = response.get_json(silent=True) or {}

    student_codes = []
    for day in body.get("data", []) or []:
        for row in day.get("attendances", []) or []:
            student_codes.append(row.get("student_code"))

    print(f"\n--- {label} ---")
    print("HTTP:", response.status_code)
    print("Trạng thái:", body.get("status"))
    print("Mã Thiếu nhi trả về:", student_codes)
    print("Thông báo:", body.get("message"))
PY
```

Kết quả trước khi sửa:

| Trường hợp  | HTTP | Dữ liệu trả về |
| ----------- | ---: | -------------- |
| A xem lớp A |  200 | `HQ261009S1`   |
| A xem lớp B |  200 | `HQ261009S2`   |
| B xem lớp B |  200 | `HQ261009S2`   |

Kết quả đáng chú ý nhất là Teacher A nhận được dữ liệu của `HQ261009S2`, dù trong dữ liệu thử nghiệm, A chỉ được phân công vào lớp A.

Từ đây, tôi có một hành vi có thể tái hiện trên local để tiếp tục điều tra. Nếu quy tắc nghiệp vụ yêu cầu Teacher chỉ xem lớp mình phụ trách, đây là dấu hiệu của khả năng thiếu kiểm tra quyền truy cập trên từng đối tượng (_object-level authorization_).

Tôi vẫn cần phân biệt hai điều: kết quả thử nghiệm cho biết code local đang phản hồi thế nào; còn việc hành vi đó có vi phạm chính sách thực tế hay không phụ thuộc vào quy tắc phân quyền của hệ thống.

---

## 5. Implementing a local fix

Tôi quay lại `getAttendancesByCourse()` và bổ sung kiểm tra ngay sau khi xác nhận lớp tồn tại, trước khi truy vấn danh sách điểm danh.

Bản sửa sử dụng `getUserCourses()` để lấy những lớp được gán cho user trong năm học tương ứng. Quyền truy cập chỉ được chấp nhận nếu tìm thấy lớp có đúng mã, có vai trò `teacher` hoặc `assistant`, và chưa bị đánh dấu bỏ phân công.

```python
user_courses = course_service.getUserCourses(
    user_code=g.user.code,
    year_code=course.get('year_code')
)

has_access = any(
    c.get('code') == code
    and c.get('level') in (
        UserLevel.TEACHER.value,
        UserLevel.ASSISTANT.value
    )
    and not c.get('is_abandoned')
    for c in user_courses
)

if not has_access:
    abort(403, "Bạn không có quyền xem điểm danh chi đoàn này")
```

Tôi chọn cách kiểm tra này vì nó tận dụng quan hệ phân công có sẵn trong database và không yêu cầu gọi dịch vụ IAM từ môi trường thử nghiệm local.

Phạm vi sửa được giữ nhỏ: chỉ bổ sung kiểm tra quyền đọc ở endpoint attendance đang điều tra. Tôi chưa sửa các endpoint export, cập nhật attendance hay các API khác.

---

## 6. Retesting after the fix

Tôi chạy lại cùng bộ Flask test client với ba trường hợp ban đầu, không thay đổi dữ liệu giả hoặc các request.

Kết quả sau khi sửa:

|Trường hợp|Trước sửa|Sau sửa|
|---|--:|--:|
|Teacher A xem lớp A|200|200|
|Teacher A xem lớp B|200|403|
|Teacher B xem lớp B|200|200|

Ở ca Teacher A xem lớp B, response sau sửa có trạng thái `forbidden`, không trả về mã Thiếu nhi nào và có thông báo:

```text
Bạn không có quyền xem điểm danh chi đoàn này
```

Ba kết quả đều phù hợp với quy tắc phân quyền mà tôi đang thử nghiệm: người được phân công vẫn xem được lớp của mình, còn người không được phân công bị từ chối.

Tôi dùng lệnh sau để kiểm tra chính xác những thay đổi trong source:

```bash
git diff -- server/route/course.py
```

Diff cho thấy thay đổi chức năng tập trung vào việc bổ sung kiểm tra phân công trong `getAttendancesByCourse()`. Dòng cuối file được thêm newline; thay đổi đó không làm đổi logic.

---

## 7. What I learned

Ban đầu, tôi nhìn vấn đề từ một biểu hiện đơn giản: route có `@authn` và có thể trả về dữ liệu điểm danh. Trong quá trình điều tra, tôi hiểu rõ hơn rằng xác thực (_Authentication_) và phân quyền (_Authorization_) giải quyết hai câu hỏi khác nhau.

- **Authentication:** người gửi request đã được xác thực chưa?
    
- **Authorization:** người đó có được phép truy cập lớp cụ thể đang yêu cầu không?
    

Việc gọi một endpoint với session hợp lệ không tự chứng minh rằng người dùng có quyền đọc mọi lớp. Quyền cần được kiểm tra theo tài nguyên mà request đang nhắm tới.

Tôi cũng học được cách thu nhỏ một câu hỏi bảo mật thành thí nghiệm có thể kiểm chứng: tạo hai vai trò với phân công khác nhau, tạo dữ liệu giả, đo kết quả trước khi sửa, sửa một điểm nhỏ rồi chạy lại đúng những ca đó.

Điểm quan trọng không chỉ là nhìn thấy `200` hoặc `403`, mà là biết mỗi request đang kiểm tra giả thuyết nào và dữ liệu trả về chứng minh được điều gì.

---

## 8. Conclusion and limitations

Trong môi trường local, tôi đã:

1. Tạo một bộ dữ liệu giả gồm hai Teacher, hai lớp và hai Thiếu nhi.
    
2. Tái hiện việc Teacher A đọc được điểm danh lớp B trước khi bổ sung kiểm tra phân công.
    
3. Bổ sung kiểm tra quyền truy cập lớp tại endpoint attendance.
    
4. Chạy lại ba ca thử nghiệm và thu được kết quả `200`, `403`, `200` như mong đợi.
    
5. Lưu lại diff để xác định phạm vi thay đổi trong source.
    

Kết quả hiện tại cho thấy bản sửa hoạt động đúng với bộ dữ liệu và quy tắc đang thử nghiệm. Tuy nhiên, đây chưa phải bằng chứng xác nhận hệ thống production có cùng hành vi; tôi không dùng dữ liệu thật trong các thử nghiệm này.

Phiên đăng nhập được dựng trực tiếp bằng Flask test client, nên quy trình đăng nhập thật chưa được kiểm tra. Chính sách phân quyền thực tế cũng cần được xác nhận với người phụ trách. Ngoài ra, vì `getUserCourses()` có cache, hành vi khi phân công được thay đổi hoặc thu hồi vẫn cần được kiểm tra riêng trước khi coi bản sửa là hoàn chỉnh.

Đây là một cuộc điều tra cục bộ có thể tái hiện được, chưa phải một bản vá đã được triển khai hoặc một lỗ hổng production đã được xác nhận.