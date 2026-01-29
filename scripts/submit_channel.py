import random
from utils.http import post
from config.auth import BASE_URL
from config.constants import COMPANY_ID, PARTICIPANTS
from config.channel import CHANNEL_ITEMS, PRODUCT_ID, VISIT_DURATION_RANGE
from config.pharmacy import SUMMARY_POOL

def pick_channel_items():
    if not CHANNEL_ITEMS:
        return []
    count = random.randint(1, len(CHANNEL_ITEMS))
    return random.sample(CHANNEL_ITEMS, count)

def submit_channel_visit(channel, start_time):
    if not PRODUCT_ID:
        return False
    clerks = channel.get("clerks") or []
    if not clerks:
        return False

    clerk = random.choice(clerks)

    payload = {
        "channelClerkIds": [clerk["id"]],
        "visitDuration": random.randint(*VISIT_DURATION_RANGE),
        "channelItems": pick_channel_items(),
        "channelId": channel["channelId"],
        "participants": PARTICIPANTS,
        "companyId": COMPANY_ID,
        "startTime": start_time,
        "products": [{
            "productId": PRODUCT_ID,
            "summary": random.choice(SUMMARY_POOL)
        }],
        "payments": None,
        "imageList": [],
        "visitAddress": None,
        "deliveryAreaList": channel.get("deliveryAreas") or []
    }

    r = post(f"{BASE_URL}/api/visit/channel", json=payload)
    return r.status_code == 200
