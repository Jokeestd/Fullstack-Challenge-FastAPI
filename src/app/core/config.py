## load application settings
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import (Field)

### Base settings
class Settings(BaseSettings):
  db_user: str = Field(validation_alias="POSTGRES_USER")
  db_password: str = Field(validation_alias="POSTGRES_PASSWORD")
  db_name: str = Field(validation_alias="POSTGRES_DB")
  db_port: int = Field(validation_alias="POSTGRES_PORT")

  model_config = SettingsConfigDict(env_file=".env")
