from playwright.sync_api import Page, expect

URL = "http://127.0.0.1:8000/calculator"


def test_power(page: Page):
    page.goto(URL)

    page.locator("#a").fill("2")
    page.locator("#b").fill("3")
    page.locator("#operation").select_option("Power")

    page.get_by_role("button", name="Calculate").click()

    expect(page.locator("#result")).to_have_text("Result: 8")


def test_modulus(page: Page):
    page.goto(URL)

    page.locator("#a").fill("10")
    page.locator("#b").fill("3")
    page.locator("#operation").select_option("Modulus")

    page.get_by_role("button", name="Calculate").click()

    expect(page.locator("#result")).to_have_text("Result: 1")