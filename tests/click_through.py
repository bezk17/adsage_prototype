"""Clicks through the prototype and reports page errors.

Setup:  pip install playwright && playwright install chromium
Run:    python tests/click_through.py
"""
from pathlib import Path
from playwright.sync_api import sync_playwright

PAGE = (Path(__file__).resolve().parent.parent / "index.html").as_uri()


def run(page):
    def click(name):
        page.get_by_role("button", name=name).first.click()

    def tab(name):
        page.locator(f"#tabs [data-go={name}]").click()

    # Unclear screenshot, then type the numbers and fix the unmatched ad name
    click("See what a bad")
    click("type the three")
    click("Looks right")
    assert page.inner_text("#checkErr").strip(), "should ask for the missing name"
    page.select_option("#map-c", "ny anarkali")
    click("Looks right")
    page.wait_for_selector("#amt", timeout=9000)

    # Change the amount, say no, bring it back
    page.fill("#amt", "7000")
    page.fill("#amt", "4000")
    click("Not now")
    click("Show it again")

    # New ad with too few orders
    page.locator(".link[data-ad=c]").click()
    click("What would")
    click("Remind me")
    click("Skip to Sat")
    click("Back to my ads")

    # Make the change by hand and open past calls
    click("Show me how")
    click("I've done")
    click("See past calls")

    # Version 2 preview: connect Meta, approve, undo, decline
    tab("connect")
    click("Continue to Meta")
    page.locator("dialog [data-act=allow]").click()
    click("Approve both")
    tab("approve")
    click("Undo")
    click("Decline")
    click("The timing")
    click("Show the changes")
    click("Disconnect Meta")
    tab("about")


with sync_playwright() as p:
    browser = p.chromium.launch()
    for scheme in ("light", "dark"):
        errors = []
        page = browser.new_page(viewport={"width": 1366, "height": 768}, color_scheme=scheme)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(PAGE)
        run(page)
        assert not errors, errors
        print(f"{scheme} mode: passed, no page errors")
        page.close()
    browser.close()
