from config.env import get_env

PHARMACY_PRODUCT_ID = get_env("ECAISYS_PHARMACY_PRODUCT_ID", default="")

PHARMACY_PRODUCTS = [{
    "productId": PHARMACY_PRODUCT_ID
}]

SUMMARY_POOL = [
    "广谱安全的抗抑郁药，适用于更多的人群",
    "多项权威论证支持中重度抑郁首选药物",
    "药物作用少联合用药安全",
    "显著改善心血管疾病患者的抑郁症状且不影响心脏功能",
    "安全性高-肾功能不全者也可安全使用无需剂量调整",
    "FDA批准≥6岁儿童"
]

VISIT_DURATION_RANGE = (15, 35)   # 药店明显比医生久
