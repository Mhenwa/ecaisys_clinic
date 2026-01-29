from datetime import datetime
from scripts.scheduler import run_doctor, run_pharmacy, run_channel

if __name__ == "__main__":
    # # 填写临床拜访
    # run_doctor(
    #     start_date=datetime(2025, 7, 4),
    #     end_date=datetime(2025, 7, 31), # 均为闭区间 [4, 31]
    #     min_cnt=1,
    #     max_cnt=3 # 控制一天最多几条记录，此处为[1, 3]
    # )

    # # 填写药店拜访
    # run_pharmacy(
    #     start_date=datetime(2025, 7, 4),
    #     end_date=datetime(2025, 7, 31),
    #     min_cnt=1,
    #     max_cnt=1
    # )

    # 填写渠道拜访
    run_channel(
        start_date=datetime(2025, 7, 24),
        end_date=datetime(2025, 7, 31),
        min_cnt=1,
        max_cnt=1
    )
