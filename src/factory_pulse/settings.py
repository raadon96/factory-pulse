from pathlib import Path

# from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_prefix="FP_",
        extra="ignore",
    )

    data_dir: Path = PROJECT_ROOT / "data"
    # db_url: SecretStr  # no default, so it must be set

    @property
    def raw_dir(self) -> Path:
        return self.data_dir / "raw"


settings = Settings()
