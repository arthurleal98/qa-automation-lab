import re
from pathlib import Path

from behave.model_core import Status

from config.settings import load_settings
from config.webdriver_factory import create_webdriver


def before_all(context):
    context.settings = load_settings(context.config.userdata)
    context.base_url = context.settings.base_url


def before_scenario(context, scenario):
    if context.config.dry_run or "web" not in scenario.effective_tags:
        return

    context.driver = create_webdriver(context.settings)


def after_scenario(context, scenario):
    driver = getattr(context, "driver", None)
    if driver is None:
        return

    try:
        if scenario.status == Status.failed:
            screenshot_dir = Path("reports/screenshots")
            screenshot_dir.mkdir(parents=True, exist_ok=True)
            scenario_name = re.sub(r"[^a-zA-Z0-9_-]+", "_", scenario.name)
            driver.save_screenshot(screenshot_dir / f"{scenario_name}.png")
    finally:
        driver.quit()
