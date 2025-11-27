import json

from cache.redis_client_getter import redis_client
from datetime import datetime

def get_last_requests(amount: int) -> list[dict]:
    """
    Fetched a list of last requests from redis "requests" list
    :param amount: int
    :return: list of dictionaries
    """
    r = redis_client
    if requests := r.get("requests"):
        requests = json.loads(requests)
        requests.sort(key=lambda x: datetime.timestamp(datetime.fromisoformat(x['timestamp'])), )
    else:
        requests = []
    return requests[-amount:] if amount else requests

def add_request(base_currency: str, needed_currency: str, rate: float, timestamp: datetime) -> bool:
    """
    Adds a dict with last request information to the "requests" list in redis
    :param base_currency: str
    :param needed_currency: str
    :param rate: float
    :param timestamp: datetime
    :return: True if success
    """
    r = redis_client
    if requests := r.get('requests'):
        requests = json.loads(requests)
    else:
        r.set('requests', json.dumps([]))
        requests = []
    new_request = {  # Could use pydantic, but this project is too miniscule for that
        'base_currency': base_currency,
        'needed_currency': needed_currency,
        'rate': rate,
        'timestamp': timestamp.isoformat()
    }
    requests.append(new_request)
    r.set('requests', json.dumps(requests))
    return True

def add_user(user_id: str) -> bool:
    """
    Adds user to "users" in redis
    :param user_id: str
    :return: True if success
    """
    r = redis_client
    if users := r.get('users'):
        users = json.loads(users)
    else:
        users = []
    users.append(user_id)
    r.set('users', json.dumps(users))
    return True

def get_user(user_id: str) -> bool:
    """
    Check if user is in redis, True if it does, false otherwise
    :param user_id:
    :return: bool
    """
    r = redis_client
    if users := r.get('users'):
        users = json.loads(users)
        if user_id in users:
            return True
    return False

def set_last_timestamp(user_id) -> bool:
    """
    Sets user_id:timestamp in redis
    :param user_id: str
    :return: True if success
    """
    r = redis_client
    r.set(user_id, datetime.now().isoformat())
    return True

def get_last_timestamp(user_id: str) -> datetime:
    """
    Fetched the last time user did something
    :param user_id: str
    :return: datetime
    """
    r = redis_client
    if timestamp := r.get(user_id):
        timestamp = datetime.fromisoformat(timestamp)
    else:
        timestamp = datetime.fromtimestamp(0)
    return timestamp