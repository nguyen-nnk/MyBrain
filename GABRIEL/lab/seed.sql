-- Fake data for the G4br13l attendance authorization lab.
-- Intended ONLY for the local gabriel_dev database.
-- Re-running this file replaces records carrying the HQ261009 test prefix.

START TRANSACTION;

DELETE FROM attendance
WHERE code LIKE 'HQ261009%'
   OR course_code LIKE 'HQ261009%';

DELETE FROM timetable
WHERE course_code LIKE 'HQ261009%';

DELETE FROM users_courses
WHERE user_code LIKE 'HQ261009%'
   OR course_code LIKE 'HQ261009%';

DELETE FROM user
WHERE code LIKE 'HQ261009%';

DELETE FROM course
WHERE code LIKE 'HQ261009%';

DELETE FROM grade
WHERE code = 'HQ261009G';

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
    ('HQ261009T1', 'teacher', 'Test', 'Teacher', 'A', 'male',   1, 1, 'HQ-LAB'),
    ('HQ261009T2', 'teacher', 'Test', 'Teacher', 'B', 'female', 1, 1, 'HQ-LAB'),
    ('HQ261009S1', 'student', 'Test', 'Student', 'A', 'male',   1, 1, 'HQ-LAB'),
    ('HQ261009S2', 'student', 'Test', 'Student', 'B', 'female', 1, 1, 'HQ-LAB');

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
    ('HQ261009S1', 'HQ261009A', '2024-01-07', 'attendant', NULL, 'HQ-LAB'),
    ('HQ261009S2', 'HQ261009B', '2024-01-07', 'absence_no_reason', NULL, 'HQ-LAB');

COMMIT;
