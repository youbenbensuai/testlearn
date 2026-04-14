import pytest
from ..base.browser import Browser

@pytest.fixture(scope="session")
def config(pytestconfig):
    return {
        "base_url": pytestconfig.getini("base_url"),
        "headless": pytestconfig.getini("headless") == "True",
        "timeout": int(pytestconfig.getini("timeout") or 10)
    }

@pytest.fixture(scope="function")
def driver(config):
    browser = Browser(
        headless=config["headless"],
        timeout=config["timeout"]
    )
    yield browser.driver
    browser.quit()

@pytest.fixture
def base_url(config):
    return config["base_url"]
