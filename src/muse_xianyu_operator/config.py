from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="MUSE_XY_", env_file=".env", extra="ignore")

    database_path: str = "data/operator.db"
    guanjia_app_key: str = ""
    guanjia_app_secret: str = ""
    guanjia_base_url: str = "https://open.goofish.pro"
    delivery_timeout_hours: int = 24
    low_stock_threshold: int = 3


def get_settings() -> Settings:
    return Settings()
