from playwright.sync_api import sync_playwright

def test_cart():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        # Ir al frontend local
        page.goto("http://localhost:8080")

        # Login de cliente
        page.click("text=My Account")
        page.click("text=Login")
        page.fill("#input-email", "opencart@yopmail.com")
        page.fill("#input-password", "opencartpass")
        page.click("input[value='Login']")
        assert page.is_visible("text=My Account")
        print("✅ Login de cliente exitoso en frontend")

        # Buscar producto
        page.fill("input[name='search']", "iPhone")
        page.click("button.btn.btn-default.btn-lg")

        # Abrir producto
        product_link = page.locator("//*[@id='content']/div[3]/div/div/div[2]/div[1]/h4/a")
        product_link.scroll_into_view_if_needed()
        product_link.click()
        print("✅ Producto encontrado y abierto")

        # Añadir al carrito
        page.wait_for_selector("button#button-cart")
        page.locator("button#button-cart").scroll_into_view_if_needed()
        page.click("button#button-cart")
        assert page.is_visible("text=Success")
        print("✅ Producto añadido al carrito")

        # Ir al carrito
        page.click("text=Shopping Cart")
        page.wait_for_selector("h1:has-text('Shopping Cart')")
        assert page.is_visible("h1:has-text('Shopping Cart')")
        print("✅ Página de carrito abierta correctamente")

        # Click en el botón de checkout
        checkout_button = page.locator("//*[@id='content']/div[3]/div[2]/a")
        checkout_button.scroll_into_view_if_needed()
        checkout_button.click()

        # Validar que se abre la página de checkout
        page.wait_for_selector("h1:has-text('Checkout')")
        assert page.is_visible("h1:has-text('Checkout')")
        print("✅ Flujo de checkout iniciado correctamente")

        browser.close()
