from config.env import get_env, get_env_int, get_env_json

COMPANY_ID = get_env("ECAISYS_COMPANY_ID", required=True)

PARTICIPANTS = get_env_json("ECAISYS_PARTICIPANTS", default=[])

PRODUCTS = get_env_json("ECAISYS_PRODUCTS", default=[])

VISIT_TYPE = get_env_int("ECAISYS_VISIT_TYPE", default=2)
