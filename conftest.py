import pytest
import yaml
import os
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="session")
def config():
    env = os.getenv("ENV", "qa").lower()

    with open("config/config.yaml") as file:
        config = yaml.safe_load(file)

    if env not in config:
        raise KeyError(
            f"Environment '{env}' not found in config.yaml. "
            f"Available environments: {list(config.keys())}"
        )

    return config[env]

# ---------- DRIVER SETUP ----------
@pytest.fixture(scope="function")
def setup(config, request):
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    driver.implicitly_wait(config["implicit_wait"])
    driver.get(config["base_url"])

    # attach driver to node
    request.node.driver = driver

    yield driver
    driver.quit()


# ---------- ALLURE SCREENSHOT ON FAILURE ----------
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = getattr(item, "driver", None)
        if driver:
            screenshots_dir = "reports/screenshots"
            os.makedirs(screenshots_dir, exist_ok=True)

            screenshot_path = os.path.join(
                screenshots_dir, f"{item.name}.png"
            )

            driver.save_screenshot(screenshot_path)

            # Attach screenshot to Allure
            with open(screenshot_path, "rb") as image:
                allure.attach(
                    image.read(),
                    name=item.name,
                    attachment_type=allure.attachment_type.PNG
                )