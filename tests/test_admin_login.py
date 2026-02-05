from playwright.sync_api import sync_playwright

def test_admin_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)  # slow_mo para ver pasos
        page = browser.new_page()

        # Ir al admin local
        page.goto("http://localhost:8080/admin")

        # Completar credenciales (ajusta según lo que pusiste en el instalador)
        page.fill("#input-username", "admin")
        page.fill("#input-password", "admin")

        # Click en login
        page.click("button[type='submit']")

        # Validar que aparece el dashboard
        assert page.is_visible("text=Dashboard")

        print("✅ Login al admin exitoso")

        browser.close()
