from config.constants import COMPANY_ID, VISIT_TYPE
from config.env import get_env

BASE_URL = get_env("ECAISYS_BASE_URL", default="https://ys.ecaisys.com")

TOKEN = get_env("ECAISYS_TOKEN", required=True)

COOKIE = get_env("ECAISYS_COOKIE", required=True)

COMMON_HEADERS = {
    "Authorization": TOKEN,
    "Accept": "application/json, text/plain, */*",
    "Content-Type": "application/json;charset=UTF-8",
    "Origin": "https://ys.ecaisys.com",
    "Referer": "https://ys.ecaisys.com/",
    "companyid": COMPANY_ID,
    "companytype": str(VISIT_TYPE),
    "Cookie": COOKIE,
    "User-Agent": "Mozilla/5.0",
}
