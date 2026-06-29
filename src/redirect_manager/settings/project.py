from redirect_manager.settings.environment import env

REDIRECT_IDENTIFIER_LENGTH = env.int("REDIRECT_IDENTIFIER_LENGTH", 8)
