from playwright.sync_api import sync_playwright

def test_search():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()

        page.goto("http://localhost:8080")

        page.click("text=My Account")
        page.click("text=Login")

        page.fill("#input-email", "opencart@yopmail.com")
        page.fill("#input-password", "opencartpass")
        page.click("input[value='Login']")

        assert page.is_visible("text=My Account")
        print("✅ Login de cliente exitoso en frontend")

        page.fill("input[name='search']", "iPhone")
        page.click("button.btn.btn-default.btn-lg")  
        assert page.is_visible("text=iPhone")
        page.screenshot(path="test-results/search.png")
        print("✅ Búsqueda de producto exitosa")

        browser.close()
