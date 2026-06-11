## Task - API Response Validator

### Description

You are given a set of simulated REST API responses represented as Python dictionaries — similar to what `json.loads()` would return after a real HTTP request. You need to write a validator that checks each response for correctness.

responses:
[
    {"status": 200, "body": {"user_id": 101, "name": "Alice", "email": "alice@example.com", "role": "admin"}},
    {"status": 200, "body": {"user_id": 102, "name": "", "email": "bob@example.com", "role": "viewer"}},
    {"status": 200, "body": {"user_id": 103, "email": "carol@example.com", "role": "editor"}},
    {"status": 404, "body": {"error": "User not found"}},
    {"status": 200, "body": {"user_id": 105, "name": "Eve", "email": "not-an-email", "role": "viewer"}},
    {"status": 500, "body": {"error": "Internal Server Error"}},
    {"status": 200, "body": {"user_id": 106, "name": "Frank", "email": "frank@corp.io", "role": "superadmin"}},
]

Write a program that checks each response according to the following rules:

1. The `status` must be equal to `200`. If it is not, mark the response as `SKIP` and provide the reason.
2. The `body` must contain all required fields: `user_id`, `name`, `email`, `role`.
3. The `name` field must not be an empty string.
4. The `email` field must contain both `@` and `.` characters as a minimal email format validation.
5. The `role` field must be one of the allowed values: `admin`, `editor`, `viewer`.

For each response, the program should print the validation status: `PASS`, `FAIL`, or `SKIP`, together with a list of specific failure reasons.

At the end, the program should print a validation summary.

### Recommended Tools:

`dict.get()`, `in` operator, `list` for collecting errors, `for` loop, `if/elif/else`, `f-string`, `str` methods, a function that accepts an argument and returns a result using `def`.

### Expected Output:

[Response 1] ✅ PASS
[Response 2] ❌ FAIL — ['name is empty']
[Response 3] ❌ FAIL — ['missing fields: name']
[Response 4] ⏭  SKIP — status 404
[Response 5] ❌ FAIL — ['invalid email format']
[Response 6] ⏭  SKIP — status 500
[Response 7] ❌ FAIL — ['invalid role: superadmin']

=== VALIDATION SUMMARY ===
PASS : 1
FAIL : 4
SKIP : 2

Pay attention: the errors in Response 5 and Response 7 are different. Read the input data carefully.