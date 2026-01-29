import os
import sys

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

def fetch_all_customers():
    page = 1
    page_size = 100
    all_customers = {}
    visitDate = "2025-07-01" # 大体在一个月份即可
    departmentIds = "14,24,35,60,721,742" # %2C是逗号, 14%2C24%2C35%2C60%2C721%2C742

    while True:
        params = {
            "keyword": "",
            "pageNo": page,
            "pageSize": page_size,
            "hospitalIds": "",
            "departmentIds": departmentIds,
            "needMonthVisitCount": "true",
            "isUserData": "true",
            "visitDate": visitDate,
        }

        r = get(
            f"{BASE_URL}/api/customers/contacts/{COMPANY_ID}/user",
            params=params
        )

        data = r.json()
        if not data:
            break

        for c in data:
            all_customers[c["id"]] = c

        page += 1
        print(page)
        # 大多数时候我们并不需要全部的数据，只保存一部分够用即可
        if page >= 30: # 30 * 100 = 3000 条数据，在一个月内够用了

            break

    save_json("data/customerId.json", list(all_customers.values()))
    print(f"共拉取客户数：{len(all_customers)}")

if __name__ == "__main__":
    fetch_all_customers()
