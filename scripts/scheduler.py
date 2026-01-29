import random
from datetime import datetime, timedelta
from collections import defaultdict

from utils.time_utils import pick_time_slot
from scripts.submit_pharmacy import submit_pharmacy_visit
from scripts.submit_channel import submit_channel_visit
from utils.file_utils import load_json, save_json
from scripts.submit_visit import submit_visit


def run_doctor(start_date, end_date, min_cnt, max_cnt):
    customers = load_json("data/customerId.json", [])
    times = load_json("data/times.json", {})
    print("load success")

    by_hospital = defaultdict(list)
    for c in customers:
        by_hospital[c["hospitalId"]].append(c)

    print("parse customer success")

    for i in range((end_date - start_date).days + 1):
        
        day = start_date + timedelta(days=i)
        date_str = day.strftime("%Y-%m-%d")

        print(date_str)
        times.setdefault(date_str, [])

        today_need = random.randint(min_cnt, max_cnt)
        hospitals = list(by_hospital.keys())
        random.shuffle(hospitals)

        count = 0
        for hid in hospitals:
            if count >= today_need:
                break

            slot = pick_time_slot(times[date_str])
            if not slot:
                continue

            customer = random.choice(by_hospital[hid])
            start_time = f"{date_str} {slot.split('-')[0]}:00"
            print(customer["id"], " ", start_time)

            if submit_visit(customer["id"], start_time):
                times[date_str].append(slot)
                count += 1

        print(f"{date_str} 完成 {count} 条")

    save_json("data/times.json", times)



def run_pharmacy(start_date, end_date, min_cnt, max_cnt):
    pharmacys = load_json("data/pharmacyClerk&pharmacyIds.json", [])
    times = load_json("data/times_pharmacy.json", {})

    for i in range((end_date - start_date).days + 1):
        day = start_date + timedelta(days=i)
        date_str = day.strftime("%Y-%m-%d")
        times.setdefault(date_str, [])

        today_need = random.randint(min_cnt, max_cnt)
        random.shuffle(pharmacys)
        print(date_str)
        count = 0
        for p in pharmacys:
            if count >= today_need:
                break

            slot = pick_time_slot(times[date_str])
            if not slot:
                continue

            start_time = f"{date_str} {slot.split('-')[0]}:00"
            print(p["pharmacyId"], " ", start_time)
            if submit_pharmacy_visit(p, start_time):
                times[date_str].append(slot)
                count += 1

        print(f"[药店] {date_str} 完成 {count} 条")

    save_json("data/times_pharmacy.json", times)


def run_channel(start_date, end_date, min_cnt, max_cnt):
    channels = load_json("data/channel.json", [])
    times = load_json("data/times_channel.json", {})

    for i in range((end_date - start_date).days + 1):
        day = start_date + timedelta(days=i)
        date_str = day.strftime("%Y-%m-%d")
        times.setdefault(date_str, [])

        today_need = random.randint(min_cnt, max_cnt)
        random.shuffle(channels)
        print(date_str)
        count = 0
        for c in channels:
            if count >= today_need:
                break

            slot = pick_time_slot(times[date_str])
            if not slot:
                continue

            start_time = f"{date_str} {slot.split('-')[0]}:00"
            print(c["channelId"], " ", start_time)
            if submit_channel_visit(c, start_time):
                times[date_str].append(slot)
                count += 1

        print(f"[渠道] {date_str} 完成 {count} 条")

    save_json("data/times_channel.json", times)
