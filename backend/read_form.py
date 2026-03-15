import json

def read_user_json():
    try:
        with open('users.json', 'r') as file:
            data = json.load(file)
            return data
    except FileNotFoundError:
        return {"error": "users.json file not found"}
    except json.JSONDecodeError:
        return {"error": "Invalid JSON format"}