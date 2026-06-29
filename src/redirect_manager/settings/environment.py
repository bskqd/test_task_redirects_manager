import os

import environ

__all__ = ["env"]

settings_folder = environ.Path(__file__) - 1
env_root_folder = settings_folder - 3

env = environ.Env()
env_file = os.path.join(env_root_folder, ".env")
if os.path.exists(env_file):
    environ.Env.read_env(env_file=env_file)
