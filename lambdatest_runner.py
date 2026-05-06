"""Run the 3 Selenium-101 scenarios on LambdaTest cloud.

Usage (PowerShell):
    $env:LT_USERNAME   = "<your-LambdaTest-username>"
    $env:LT_ACCESS_KEY = "<your-LambdaTest-access-key>"
    python lambdatest_runner.py
"""
from __future__ import annotations

import os
import sys
import time
import traceback
from pathlib import Path

# Load .env if present
ROOT = Path(__file__).resolve().parent
env_file = ROOT / ".env"
if env_file.exists():
    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip())

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions

try:
    from selenium.webdriver.remote.client_config import ClientConfig
except Exception:
    ClientConfig = None  # type: ignore

try:
    import certifi
    _CA_BUNDLE = certifi.where()
except ImportError:
    _CA_BUNDLE = None

from pages.home_page import HomePage
from pages.simple_form_page import SimpleFormPage
from pages.drag_drop_sliders_page import DragDropSlidersPage
from pages.input_form_page import InputFormPage

BASE_URL = "https://www.testmuai.com/selenium-playground/"
LT_HUB = "https://{user}:{key}@hub.lambdatest.com/wd/hub"


def build_driver(test_name: str) -> webdriver.Remote:
    username = os.environ.get("LT_USERNAME")
    access_key = os.environ.get("LT_ACCESS_KEY")
    if not username or not access_key:
        raise RuntimeError("Set LT_USERNAME and LT_ACCESS_KEY env vars.")

    options = ChromeOptions()
    options.browser_version = "dev"
    options.platform_name = "Windows 10"

    lt_options = {
        "username": username,
        "accessKey": access_key,
        "visual": True,
        "video": True,
        "network": True,
        "build": "Testak",
        "project": "Lala",
        "smartUI.project": "Smartone",
        "name": test_name or "Testmu",
        "tunnel": False,
        "w3c": True,
        "plugin": "python-python",
        "accessibility": True,
    }
    options.set_capability("LT:Options", lt_options)

    hub = LT_HUB.format(user=username, key=access_key)

    # Selenium 4 + urllib3 v2 ignores SSL_CERT_FILE; pass CA via ClientConfig.
    # Set LT_INSECURE_SSL=1 if a corporate proxy MITM-intercepts TLS.
    if ClientConfig is not None:
        cc_kwargs: dict = {"remote_server_addr": hub}
        if os.getenv("LT_INSECURE_SSL", "").lower() in {"1", "true", "yes"}:
            cc_kwargs["ignore_certificates"] = True
        elif _CA_BUNDLE:
            cc_kwargs["ca_certs"] = _CA_BUNDLE
        client_config = ClientConfig(**cc_kwargs)
        return webdriver.Remote(
            command_executor=hub, options=options, client_config=client_config
        )
    return webdriver.Remote(command_executor=hub, options=options)


# ---------- Scenarios ----------

def scenario_simple_form(driver):
    driver.get(BASE_URL)
    HomePage(driver).go_to_simple_form_demo()
    page = SimpleFormPage(driver)
    msg = "Welcome to TestMu AI"
    page.enter_message(msg)
    page.click_get_checked_value()
    shown = page.get_displayed_message()
    assert shown == msg, f"Expected {msg!r}, got {shown!r}"


def scenario_drag_drop(driver):
    driver.get(BASE_URL)
    HomePage(driver).go_to_drag_drop_sliders()
    page = DragDropSlidersPage(driver)
    page.set_value(95)
    val = page.get_value()
    assert val == 95, f"Expected slider value 95, got {val!r}"


def scenario_input_form(driver):
    driver.get(BASE_URL)
    HomePage(driver).go_to_input_form_submit()
    page = InputFormPage(driver)
    page.fill_form(name="Ankit Test", email="ankit@example.com")
    page.click_submit()
    success = page.success_message()
    assert "Thanks for contacting us" in success, f"Got: {success!r}"


SCENARIOS = [
    ("Scenario 1 - Simple Form Demo", scenario_simple_form),
    ("Scenario 2 - Drag & Drop Sliders", scenario_drag_drop),
    ("Scenario 3 - Input Form Submit", scenario_input_form),
]


def run_one(name: str, fn) -> bool:
    print(f"\n=== {name} ===", flush=True)
    driver = None
    passed = False
    try:
        driver = build_driver(name)
        fn(driver)
        passed = True
        print(f"PASS: {name}", flush=True)
    except Exception:
        traceback.print_exc()
        print(f"FAIL: {name}", flush=True)
    finally:
        if driver is not None:
            try:
                driver.execute_script(
                    f"lambda-status={'passed' if passed else 'failed'}"
                )
            except Exception:
                pass
            try:
                driver.quit()
            except Exception:
                pass
    return passed


def main() -> int:
    results = [(n, run_one(n, fn)) for n, fn in SCENARIOS]
    print("\n=== Summary ===")
    for name, ok in results:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
    return 0 if all(ok for _, ok in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
