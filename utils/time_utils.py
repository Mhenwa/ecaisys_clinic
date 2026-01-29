import random
from datetime import datetime, timedelta
from config.behavior import TIME_RANGES, TIME_WEIGHTS

def generate_time_slots():
    slots = []
    for start, end in TIME_RANGES:
        s = datetime.strptime(start, "%H:%M")
        e = datetime.strptime(end, "%H:%M")
        while s < e:
            slots.append(s.strftime("%H:%M"))
            s += timedelta(minutes=30)
    return slots

def pick_time_slot(used_slots):
    slots = generate_time_slots()
    weighted = []

    for t in slots:
        hour = t[:2]
        weighted.extend([t] * TIME_WEIGHTS.get(hour, 1))

    random.shuffle(weighted)

    for t in weighted:
        slot = f"{t}-{(datetime.strptime(t,'%H:%M')+timedelta(minutes=30)).strftime('%H:%M')}"
        if slot not in used_slots:
            return slot

    return None
