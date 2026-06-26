import json
from datetime import datetime


def parse_request(request: str):
    """
    Converts JSON string into a Python dictionary.
    """
    return json.loads(request)


def create_response(data):
    """
    Converts Python dictionary/list into JSON string.
    """
    return json.dumps(data, indent=4)


def current_time():
    """
    Returns current date-time in ISO format.
    """
    return datetime.now().isoformat()