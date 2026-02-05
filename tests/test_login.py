from playwright.sync_api import sync_playwright

def test_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("http://localhost:8080")

        page.click("text=My Account")
        page.click("text=Login")

        page.fill("#input-email", "opencart@yopmail.com")
        page.fill("#input-password", "opencartpass")

        page.click("input[value='Login']")

        assert page.is_visible("text=My Account")
        page.screenshot(path="test-results/login.png")

        print("✅ Login de cliente exitoso en frontend")

        browser.close()
