from pydantic_settings import BaseSettings
import os
from dotenv import load_dotenv
from pathlib import Path
from typing import ClassVar
from fastapi_mail import ConnectionConfig

env_path = Path(__file__).resolve().parent.parent.parent / '.env'
load_dotenv(dotenv_path=env_path)


class Settings(BaseSettings):
    database_url: str = os.getenv("DATABSE_URL")
    secret_key: str = os.getenv("SECRET_KEY")

    mail_username: str = os.getenv("MAIL_USERNAME")
    mail_password: str = os.getenv("MAIL_PASSWORD")
    mail_port: int = os.getenv("MAIL_PORT")
    mail_server: str = os.getenv("MAIL_SERVER")
    mail_starttls: bool = os.getenv("MAIL_STARTTLS")
    mail_ssl_tls: bool = os.getenv("MAIL_SSL_TLS")
    mail_from: str = os.getenv("MAIL_FROM")

    MAIL_CONFIG: ClassVar[ConnectionConfig]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.__class__.MAIL_CONFIG = ConnectionConfig(
            MAIL_USERNAME=self.mail_username,
            MAIL_PASSWORD=self.mail_password,
            MAIL_PORT=self.mail_port,
            MAIL_SERVER=self.mail_server,
            MAIL_STARTTLS=self.mail_starttls,
            MAIL_SSL_TLS=self.mail_ssl_tls,
            MAIL_FROM=self.mail_from,
            USE_CREDENTIALS=True,
            VALIDATE_CERTS=False,
        )

    class Config:
        env_file = ".env"
        extra = "allow"


settings = Settings()