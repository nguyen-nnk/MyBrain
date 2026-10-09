"""Local regression test for G4br13l attendance authorization.

Run from the Gabriel source root, where app.py and config.py are available:
    PYTHONPATH="$PWD" python /path/to/MyBrain/GABRIEL/lab/test_attendance_access.py

The script simulates an already-authenticated session. It does not test login/Casdoor.
Expected behavior for the proposed patch: 200, 403, 200.
"""
import config
from app import app

CASES = [
    ("Teacher A -> Class A (allowed)", "HQ261009T1", "HQ261009A", 200, "HQ261009S1"),
    ("Teacher A -> Class B (denied)", "HQ261009T1", "HQ261009B", 403, None),
    ("Teacher B -> Class B (allowed)", "HQ261009T2", "HQ261009B", 200, "HQ261009S2"),
]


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


def returned_student_codes(body):
    codes = []
    for day in body.get("data", []) or []:
        for row in day.get("attendances", []) or []:
            code = row.get("student_code") or row.get("code")
            if code:
                codes.append(code)
    return codes


def main():
    failed = False
    for label, teacher_code, course_code, expected_status, expected_student in CASES:
        response = make_client(teacher_code).get(
            f"/v1/courses/{course_code}/attendances"
        )
        body = response.get_json(silent=True) or {}
        codes = returned_student_codes(body)

        status_ok = response.status_code == expected_status
        data_ok = (
            expected_student in codes
            if expected_student is not None
            else response.status_code == 403 and not codes
        )
        passed = status_ok and data_ok
        print(f"{'PASS' if passed else 'FAIL'} | {label}")
        print(f"  HTTP: {response.status_code} (expected {expected_status})")
        print(f"  Student codes: {codes}")
        if not passed:
            failed = True

    if failed:
        raise SystemExit(1)
    print("\nAll attendance authorization tests passed.")


if __name__ == "__main__":
    main()
