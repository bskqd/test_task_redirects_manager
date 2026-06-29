from datetime import timedelta

from redirect_manager.settings.environment import env

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=env.int("JWT_ACCESS_LIFETIME_MINUTES", 60)),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=env.int("JWT_REFRESH_LIFETIME_DAYS", 7)),
    "AUTH_HEADER_TYPES": ("Bearer", "Token",),
    "USER_ID_FIELD": "id",
    "USER_ID_CLAIM": "user_id",
}
