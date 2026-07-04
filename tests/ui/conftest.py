"""Pytest fixtures and setup for UI tests.

Provides Playwright fixtures, logging, and screenshot-on-failure support.
Configuration values are imported from `tests.ui.config.config`.
UI tests are disabled by default. To enable them set the environment variable
`RUN_UI_TESTS=1` before running pytest.
"""

import os
import pytest

# Skip UI tests by default to avoid requiring browsers or network in CI/local runs.
if not os.getenv("RUN_UI_TESTS"):
    pytest.skip("UI tests are disabled by default. Set RUN_UI_TESTS=1 to enable.", allow_module_level=True)

from pathlib import Path
import logging
import time
from typing import Generator

from playwright.sync_api import Browser, BrowserContext, Page, Playwright, sync_playwright

from .config.config import (
    BASE_URL,
    PAGE_PATH,
    BROWSER_NAME,
    HEADLESS,
    VIEWPORT_WIDTH,
    VIEWPORT_HEIGHT,
    SCREENSHOT_ON_FAILURE,
    DEFAULT_TIMEOUT_SECONDS,
    SLOW_MO_MILLISECONDS,
)


logger = logging.getLogger("ui.tests")
if not logger.handlers:
    handler = logging.StreamHandler()
    formatter = logging.Formatter("%(asctime)s %(levelname)s %(message)s")
    handler.setFormatter(formatter)
    logger.addHandler(handler)
logger.setLevel(logging.INFO)


ARTIFACTS_DIR = Path("artifacts") / "screenshots"


def _ensure_screenshot_dir() -> None:
    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)


@pytest.fixture(scope="session")
def playwright_instance() -> Generator[Playwright, None, None]:
    """Start Playwright for the test session and stop it at the end.

    Session scope reduces overhead of starting/stopping Playwright.
    """
    logger.info("Starting Playwright engine")
    p: Playwright = sync_playwright().start()
    try:
        yield p
    finally:
        logger.info("Stopping Playwright engine")
        p.stop()


@pytest.fixture(scope="session")
def browser(playwright_instance: Playwright) -> Generator[Browser, None, None]:
    """Launch a browser for the test session.

    The browser uses configuration from `tests.ui.config.config`.
    """
    browser_name = BROWSER_NAME if BROWSER_NAME in ("chromium", "firefox", "webkit") else "chromium"
    logger.info("Launching browser: %s (headless=%s)", browser_name, HEADLESS)
    browser_launcher = getattr(playwright_instance, browser_name)
    browser: Browser = browser_launcher.launch(headless=HEADLESS, slow_mo=SLOW_MO_MILLISECONDS)
    try:
        yield browser
    finally:
        logger.info("Closing browser: %s", browser_name)
        browser.close()


@pytest.fixture(scope="function")
def browser_context(browser: Browser) -> Generator[BrowserContext, None, None]:
    """Create a fresh browser context per test for isolation.

    Applies viewport configuration from `config`.
    """
    context: BrowserContext = browser.new_context(viewport={"width": VIEWPORT_WIDTH, "height": VIEWPORT_HEIGHT})
    try:
        yield context
    finally:
        context.close()


@pytest.fixture(scope="function")
def page(browser_context: BrowserContext, request) -> Generator[Page, None, None]:
    """Create a new page, navigate to the base URL, and yield it to tests.

    Attaches the page to the test `request.node` so hooks/teardown can access it.
    """
    _ensure_screenshot_dir()
    page: Page = browser_context.new_page()
    page.set_default_timeout(DEFAULT_TIMEOUT_SECONDS * 1000)
    target_url = f"{BASE_URL.rstrip('/')}{PAGE_PATH if PAGE_PATH.startswith('/') else '/' + PAGE_PATH}"
    logger.info("Navigating to %s", target_url)
    page.goto(target_url, wait_until="networkidle")
    setattr(request.node, "page", page)
    logger.info("Starting test: %s", request.node.name)
    try:
        yield page
    finally:
        # Check test outcome reported by pytest_runtest_makereport
        rep = getattr(request.node, "rep_call", None)
        if rep is not None and rep.failed and SCREENSHOT_ON_FAILURE:
            timestamp = int(time.time())
            safe_name = request.node.name.replace("/", "_").replace(" ", "_")
            screenshot_path = ARTIFACTS_DIR / f"{safe_name}_{timestamp}.png"
            try:
                page.screenshot(path=str(screenshot_path), full_page=True)
                logger.info("Saved screenshot for failed test: %s", screenshot_path)
            except Exception:
                logger.exception("Failed to capture screenshot for %s", request.node.name)
        logger.info("Closing page for test: %s", request.node.name)
        page.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to receive test reports and attach them to the test item.

    This sets `item.rep_setup`, `item.rep_call`, and `item.rep_teardown` for
    fixtures to inspect and act upon (e.g., screenshot capture).
    """
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


def pytest_runtest_setup(item):
    logger.info("Setup for test: %s", item.name)


def pytest_runtest_teardown(item, nextitem):
    logger.info("Teardown for test: %s", item.name)
