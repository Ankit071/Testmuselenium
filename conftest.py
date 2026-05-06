"""Pytest fixtures and hooks: driver lifecycle, screenshots, network/console logs."""
from __future__ import annotations

import sys
from datetime import datetime
from pathlib import Path

import pytest

# Ensure project root is on sys.path so `framework`/`pages` import cleanly.
ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from framework.driver import DriverFactory, dump_logs  # noqa: E402
from framework.utils import get_logger  # noqa: E402

ARTIFACTS = ROOT / "artifacts"
SCREENSHOTS = ARTIFACTS / "screenshots"
LOGS = ARTIFACTS / "logs"

log = get_logger("conftest", log_file=ARTIFACTS / "test-run.log")


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption("--browser", action="store", default=None, help="chrome|firefox")
    parser.addoption("--headless", action="store_true", default=False)


@pytest.fixture(scope="session", autouse=True)
def _prepare_dirs() -> None:
    for d in (ARTIFACTS, SCREENSHOTS, LOGS):
        d.mkdir(parents=True, exist_ok=True)


@pytest.fixture()
def driver(request: pytest.FixtureRequest):
    import os

    if request.config.getoption("--browser"):
        os.environ["TEST_BROWSER"] = request.config.getoption("--browser")
    if request.config.getoption("--headless"):
        os.environ["TEST_HEADLESS"] = "true"

    drv = DriverFactory.create()
    request.node._driver = drv  # for hook access
    yield drv

    test_name = request.node.name
    try:
        dump_logs(drv, LOGS, test_name)
    except Exception as exc:
        log.warning("Log dump failed: %s", exc)
    finally:
        drv.quit()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        item._call_outcome = rep.outcome  # passed | failed | skipped
        item._call_longrepr = str(rep.longrepr) if rep.failed else ""
    if rep.when == "call" and rep.failed:
        drv = getattr(item, "_driver", None)
        if drv is not None:
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = SCREENSHOTS / f"{item.name}_{ts}.png"
            try:
                drv.save_screenshot(str(path))
                log.error("FAILURE screenshot saved: %s", path)
            except Exception as exc:
                log.warning("Screenshot failed: %s", exc)
