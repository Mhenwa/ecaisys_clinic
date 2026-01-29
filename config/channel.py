from config.env import get_env, get_env_json

CHANNEL_ITEMS = get_env_json("ECAISYS_CHANNEL_ITEMS", default=[])

PRODUCT_ID = get_env("ECAISYS_CHANNEL_PRODUCT_ID", default="")

VISIT_DURATION_RANGE = (10, 20)
