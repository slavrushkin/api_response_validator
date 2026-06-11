import json

try:
    with open("data/api_responses.json", "r", encoding="utf-8") as json_file:
        responses = json.load(json_file)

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
            return f"SKIP — status {status}"
        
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

    for count, response in enumerate(responses, start=1):
        errors_list = validate_response(response)

        if isinstance(errors_list, str):
            print(f"[Response {count}] {errors_list}")
        elif len(errors_list) == 0:
            print(f"[Response {count}] PASS")
        else:
            print(f"[Response {count}] FAIL - {errors_list}")
      
    
except FileNotFoundError:
    print("Can't opent the file or file not found")