import requests
from config.auth import COMMON_HEADERS

def get(url, params=None):
    return requests.get(url, headers=COMMON_HEADERS, params=params, timeout=10)

def post(url, json=None):
    return requests.post(url, headers=COMMON_HEADERS, json=json, timeout=10)
