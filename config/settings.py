import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    base_url: str
    browser: str
    headless: bool
    timeout: float
    page_load_timeout: float


def _as_bool(value):
    return str(value).strip().lower() in {"1", "true", "yes", "sim", "on"}


def load_settings(userdata):
    def get_value(name, default):
        return os.getenv(name.upper(), userdata.get(name, default))

    browser = str(get_value("browser", "chrome")).lower()
    supported_browsers = {"chrome", "edge", "firefox"}
    if browser not in supported_browsers:
        raise ValueError(
            f"Navegador '{browser}' não suportado. "
            f"Use uma destas opções: {', '.join(sorted(supported_browsers))}."
        )

    return Settings(
        base_url=str(get_value("base_url", "https://demoqa.com")).rstrip("/"),
        browser=browser,
        headless=_as_bool(get_value("headless", "false")),
        timeout=float(get_value("timeout", 10)),
        page_load_timeout=float(get_value("page_load_timeout", 300)),
    )
