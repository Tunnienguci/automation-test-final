import os
from dataclasses import dataclass, field

@dataclass
class Features:
    search: bool = False
    signup: bool = False
    order_history: bool = False

@dataclass
class Settings:
    base_url: str = os.getenv("BASE_URL", "https://www.saucedemo.com")
    browser: str = os.getenv("BROWSER", "chrome")  # chrome|firefox
    headless: bool = os.getenv("HEADLESS", "false").lower() == "true"
    implicit_wait: int = int(os.getenv("IMPLICIT_WAIT", 5))
    page_load_timeout: int = int(os.getenv("PAGE_LOAD_TIMEOUT", 30))
    features: Features = field(default_factory=Features)

settings = Settings()
