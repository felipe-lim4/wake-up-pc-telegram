# from pydantic_settings import BaseSettings, SettingsConfigDict
# from pydantic import Field
# class Settings(BaseSettings):
#     model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

#     ALLOWED_USER: str
#     TOKEN: str 
#     MAC_ADDRESS: str
#     HOST: str


# settings = Settings()

import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    ALLOWED_USER: int = int(os.environ["ALLOWED_USER"])
    TOKEN: str = os.environ["TOKEN"]
    MAC_ADDRESS: str = os.environ["MAC_ADDRESS"]
    HOST: str = os.getenv("HOST", "192.168.0.255")


settings = Settings()