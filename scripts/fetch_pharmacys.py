import os
import sys
from time import sleep
from random import uniform
from requests.exceptions import ReadTimeout

# 获取当前脚本所在目录
current_dir = os.path.dirname(os.path.abspath(__file__))
# 获取项目根目录（scripts的上一级）
project_root = os.path.dirname(current_dir)
# 将项目根目录加入Python路径
sys.path.append(project_root)

from utils.http import get
from utils.file_utils import save_json
from config.auth import BASE_URL
from config.constants import COMPANY_ID

def fetch_pharmacys():
    page = 1
    page_size = 10
    pharmacys = []

    while True:
        params = {
            "keyword": "",
            "pageNo": page,
            "pageSize": page_size,
            "cityName": "济南",
            "hasLocation": "",
            "type": "",
            "needMonthVisitCount": "true",
            "visitDate": "2025-07-02"
        }

        while True:
            try:
                r = get(
                    f"{BASE_URL}/api/{COMPANY_ID}/own/pharmacys",
                    params=params
                )
                break
            except ReadTimeout:
                sleep(uniform(2, 6))
        data = r.json()
        if not data:
            break
        
        pharmacys.extend(data)
        print(page)
        page += 1

        if page > 9:
            break

    return pharmacys

def fetch_clerks(pharmacy_id):
    while True:
        try:
            sleep(3)
            r = get(f"{BASE_URL}/api/pharmacy/{pharmacy_id}/clerks")
            break
        except Exception as e:
            print(e)
            input("出错信息如上，按 Enter 以继续")
    return r.json()

def run():
    result = []
    pharmacys = fetch_pharmacys()

    for p in pharmacys:
        clerks = fetch_clerks(p["pharmacyId"])
        if not clerks:
            continue
        
        print(clerks)
        result.append({
            "pharmacyId": p["pharmacyId"],
            "pharmacyName": p["name"],
            "address": p["address"],
            "clerks": clerks
        })

    save_json("data/pharmacyClerk&pharmacyIds.json", result)
    print(f"药店数量：{len(result)}")

if __name__ == "__main__":
    run()
