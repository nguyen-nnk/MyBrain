**Project:** G4br13l  
**Investigation:** Kiểm tra quyền truy cập dữ liệu điểm danh giữa các lớp  
**Environment:** Local development environment, Flask test client, MySQL  
**Status:** Đã tái hiện hành vi trên dữ liệu giả và kiểm thử bản sửa cục bộ
## 1. Environment Setup

### 1.1. Check MySQL container

```bash
docker exec gabriel-mysql mysqladmin -u gabriel -pgabriel ping
```

Expected result:

```text
mysqld is alive
```

### 1.2. Check local backend

```bash
curl -s -o /dev/null -w "HTTP %{http_code}\n" \
  http://127.0.0.1:9001/api/guest
```

Expected result:

```text
HTTP 200
```


### 1.3. Creating fake users and classes

| Đối tượng   | Mã giả       | Phân công |
| ----------- | ------------ | --------- |
| Teacher A   | `HQ261009T1` | Lớp A     |
| Teacher B   | `HQ261009T2` | Lớp B     |
| Thiếu nhi A | `HQ261009S1` | Lớp A     |
| Thiếu nhi B | `HQ261009S2` | Lớp B     |
Các câu lệnh SQL trong database `gabriel_dev`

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


## 2. Source Code Investigation

### Find attendance routes

```bash
grep -n -B 10 -A 35 "attendances" server/route/course.py
```

### Find course assignment logic

```bash
grep -R -n "getUserCourses\|users_courses" \
  server/service server/route | head -60
```

### Inspect existing functions

```bash
sed -n '135,160p' server/service/course.py
sed -n '370,405p' server/service/iam.py
```

## 3. Test Data

**Database:** `gabriel_dev`

**Fake entities:**

|Entity|Code|Assigned class|
|---|---|---|
|Teacher A|`HQ261009T1`|`HQ261009A`|
|Teacher B|`HQ261009T2`|`HQ261009B`|
|Student A|`HQ261009S1`|`HQ261009A`|
|Student B|`HQ261009S2`|`HQ261009B`|

- Grade: `HQ261009G`
    
- Attendance date: `2024-01-07`
    
- Test method: Flask test client with a simulated authenticated session.
    

## 4. Test Results

Endpoint:

```http
GET /v1/courses/<code>/attendances
```

|Test case|Before patch|After patch|
|---|--:|--:|
|Teacher A → Class A|`200 OK`|`200 OK`|
|Teacher A → Class B|`200 OK`|`403 Forbidden`|
|Teacher B → Class B|`200 OK`|`200 OK`|

## 5. Patch Verification

```bash
git diff -- server/route/course.py
```

**Expected:** A new course-assignment authorization check in `getAttendancesByCourse()` before querying attendance records.

## 6. Notes

- Tests used fake data in the local environment.
    
- Login was simulated using Flask test client.
    
- Production behavior has not been verified.
    
- Assignment-change and cache behavior still require testing.
    
- The patch has not been deployed to production or submitted as a pull request.