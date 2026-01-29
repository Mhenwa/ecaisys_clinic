import random
from utils.http import post
from config.auth import BASE_URL
from config.constants import COMPANY_ID, PARTICIPANTS
from config.pharmacy import PHARMACY_PRODUCT_ID, SUMMARY_POOL, VISIT_DURATION_RANGE

def submit_pharmacy_visit(pharmacy, start_time):
    if not PHARMACY_PRODUCT_ID:
        return False
    clerk = random.choice(pharmacy["clerks"])

    payload = {
        "pharmacyClerkIds": [clerk["pharmacyClerkId"]],
        "visitDuration": random.randint(*VISIT_DURATION_RANGE),
        "pharmacyId": pharmacy["pharmacyId"],
        "participants": PARTICIPANTS,
        "companyId": COMPANY_ID,
        "startTime": start_time,
        "products": [{
            "productId": PHARMACY_PRODUCT_ID,
            "summary": random.choice(SUMMARY_POOL)
        }],
        "imageList": [],
        "visitAddress": None
    }

    r = post(f"{BASE_URL}/api/visit/pharmacy", json=payload)
    return r.status_code == 200
