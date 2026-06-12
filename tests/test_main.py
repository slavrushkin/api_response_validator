from src.main import validate_response

def test_status_not_200():
    status = 404
    assert validate_response({"status": 404, "body": {"error": "User not found"}}) == f"SKIP - status {status}"