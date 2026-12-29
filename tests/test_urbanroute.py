"""Browser regression tests for trip planning.

From the repository root, run
    python -m pip install pytest playwright
    python -m playwright install chromium
    python -m pytest -q tests/test_urbanroute.py
"""

import os
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    # Use an isolated origin and storage for each test. No development server required.
    app = Path(__file__).resolve().parents[1] / "index.html"
    page = browser.new_page(viewport={"width": 1150, "height": 850})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.route("https://app.test/", lambda route: route.fulfill(path=app))
    page.goto("https://app.test/")
    yield page
    page.close()
    assert not errors, errors


def add(p, a, b, c, status):
    for i, v in enumerate((a, b, c)):
        p.fill("#f" + str(i), v)
    p.select_option("#status", status)
    p.click("#form button")
    assert p.input_value("#f0") == ""


def read(p, sel):
    return p.locator(sel).all_text_contents()


def confirm(p):
    p.once("dialog", lambda d: d.accept())


def test_filtered_estimates_and_bookings(page):
    p = page
    add(p, "Agra", "111.25", "2027-06-14", "Planned")
    add(p, "Delhi", "210", "2027-06-20", "Planned")
    assert "2 trips · Estimated cost: 321.25" in p.inner_text("#board")
    p.fill("#search", "Agra")
    assert "1 trip · Estimated cost: 111.25" in p.inner_text("#board")
    assert "321.25" in p.inner_text("#stats")
    p.select_option(".item select", "Booked")
    p.fill("#search", "")
    assert "1 trip · Estimated cost: 210.00" in p.inner_text("#board")
    assert "1 trip · Estimated cost: 111.25" in p.inner_text("#board")
    p.fill("#search", "no match")
    assert "No matching trips." in p.inner_text("#board")


def test_removing_a_trip_requires_confirmation_and_updates_totals(page):
    add(page, "Mumbai", "127.75", "2027-06-20", "Visited")
    add(page, "Pune", "25.25", "2027-06-22", "Booked")
    page.fill("#search", "Mumbai")
    page.once("dialog", lambda d: d.dismiss())
    page.click(".item button")
    assert read(page, ".stats strong") == ["2", "153.00"]
    confirm(page)
    page.click(".item button")
    page.reload()
    assert read(page, ".item strong") == ["Pune"]
    assert read(page, ".stats strong") == ["1", "25.25"]


def test_trip_order_can_be_changed_without_rewriting_the_itinerary(page):
    add(page, "Delhi", "12", "2027-05-10", "Booked")
    add(page, "Pune", "28", "2026-12-31", "Booked")
    saved = page.evaluate("localStorage.getItem('urbanroute-v1')")
    for value, expected in [
        ("soon", ["Pune", "Delhi"]),
        ("late", ["Delhi", "Pune"]),
        ("added", ["Delhi", "Pune"]),
    ]:
        page.select_option("#order", value)
        assert read(page, ".item strong") == expected
        assert page.evaluate("localStorage.getItem('urbanroute-v1')") == saved
        assert "40.00" in page.inner_text("#stats")
