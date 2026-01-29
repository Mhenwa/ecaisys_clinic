import random
from utils.http import post
from config.constants import *
from config.auth import BASE_URL
from config.behavior import VISIT_DURATION_RANGE

def submit_visit(customer_id, start_time):
    payload = {
        "visitDuration": random.randint(*VISIT_DURATION_RANGE),
        "customerId": customer_id,
        "participants": PARTICIPANTS,
        "companyId": COMPANY_ID,
        "startTime": start_time,
        "products": PRODUCTS,
        "type": VISIT_TYPE,
        "imageList": [],
        "visitAddress": None
    }

    r = post(f"{BASE_URL}/api/visit/add", json=payload)
    # if r.content:
    #     result_str = eval(r.content.decode('utf-8'))
    #     print(result_str)

    return r.status_code == 200
