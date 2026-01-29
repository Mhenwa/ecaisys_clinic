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

def fetch_channels():
    page = 1
    page_size = 10
    channels = []
    visit_date = "2025-07-02"
    sel_date = "2025-07-02"

    while True:
        params = {
            "keyword": "",
            "pageNo": page,
            "pageSize": page_size,
            "startDate": "",
            "endDate": "",
            "cityName": "济南",
            "selDate": sel_date,
            "visitDate": visit_date
        }

        while True:
            try:
                r = get(
                    f"{BASE_URL}/api/{COMPANY_ID}/channels/assign",
                    params=params
                )
                break
            except ReadTimeout:
                sleep(uniform(2, 6))

        data = r.json()
        if not data:
            break

        channels.extend(data)
        print(page)
        page += 1

        if page > 3:
            break

    return channels

def fetch_clerks(channel_id):
    while True:
        try:
            sleep(3)
            r = get(f"{BASE_URL}/api/channels/{channel_id}/clerks")
            break
        except Exception as e:
            print(e)
            input("出错信息如上，按 Enter 以继续")
    return r.json()

def run():
    result = []
    channels = fetch_channels()

    for c in channels:
        clerks = fetch_clerks(c["id"])
        if not clerks:
            continue
        
        print(clerks)
        result.append({
            "channelId": c["id"],
            "channelName": c["name"],
            "address": c.get("address"),
            "deliveryAreas": c.get("deliveryAreas") or [],
            "clerks": clerks
        })

    save_json("data/channel.json", result)
    print(f"渠道数量：{len(result)}")

if __name__ == "__main__":
    run()
