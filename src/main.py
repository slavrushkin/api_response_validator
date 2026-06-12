import json
from pathlib import Path



BASE_DIR = Path(__file__).resolve().parent # finds the absolute path to the src folder /home/user/api_response_validator/src
FILE_PATH = BASE_DIR.parent / "data" / "api_responses.json" # Builds the path to the data file itself, using the /src folder as a starting point (BASE_DIR).
# /home/user/api_response_validator/data/api_responses.json

try:
    with open(FILE_PATH, "r", encoding="utf-8") as json_file:
        responses = json.load(json_file)

except FileNotFoundError:
    print("Can't opent the file or file not found")

allowed_roles = ["admin", "editor", "viewer"]
required_fields = ["user_id", "name", "email", "role"]
count = 0

def validate_response(response):
    status = response.get("status")
    body = response.get("body")
    name = body.get("name")
    email = body.get("email")
    role = body.get("role")
    required_chars = ["@", "."]
    
    # Check the status:
    if status != 200:
        return f"SKIP - status {status}"
    
    # Check the body:
    errors = []
    
    for key in body.keys():
        if key not in required_fields:
            errors.append("missing fields")
            #print(errors)
    
    # Check the name:
    if name is None:
        errors.append("missing fields")
        #print(errors)
    
    if name == "":
        errors.append("missing fields: name")
        #print(errors)
    
    # Check the email:
    if not isinstance(email, str):
        errors.append("invalid email format")
        #print(errors)
    
    if not all(char in email for char in required_chars):
        errors.append("invalid email format - missing required chars")
        #print(errors)
    
    # Check the role:
    if role not in allowed_roles:
        errors.append(f"invalid role: {role}")
        #print(errors)

    return errors

if __name__ == "__main__":

    status_pass = 0
    status_fail = 0
    status_skip = 0

    for count, response in enumerate(responses, start=1):
        errors_list = validate_response(response)

        if isinstance(errors_list, str):
            print(f"[Response {count}] {errors_list}")
            status_skip += 1
        elif len(errors_list) == 0:
            print(f"[Response {count}] PASS")
            status_pass += 1
        else:
            print(f"[Response {count}] FAIL - {errors_list}")
            status_fail += 1

    print("")
    print("")
    print("=== VALIDATION SUMMARY ===")
    print(f"PASS: {status_pass}")
    print(f"FAIL: {status_fail}")
    print(f"SKIP: {status_skip}")