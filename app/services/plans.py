# Simulación de base de datos de usuarios
# Más adelante esto será una DB real

user_plans = {
    "premium_user": "premium"
}

DEFAULT_PLAN = "free"


def get_user_plan(user_id: str) -> str:
    return user_plans.get(user_id, DEFAULT_PLAN)


def is_premium(user_id: str) -> bool:
    return get_user_plan(user_id) == "premium"
