from playwright.sync_api import sync_playwright

def test_checkout_with_evidences():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        context = browser.new_context(record_video_dir="test-results/videos/")
        page = context.new_page()
        page.goto("http://localhost:8080")

        # Login de cliente
        page.click("text=My Account")
        page.click("text=Login")
        page.fill("#input-email", "opencart@yopmail.com")
        page.fill("#input-password", "opencartpass")
        page.click("input[value='Login']")
        page.screenshot(path="test-results/login.png")
        print("✅ Login de cliente exitoso en frontend")

        # Buscar producto
        page.fill("input[name='search']", "iPhone")
        page.click("button.btn.btn-default.btn-lg")
        page.screenshot(path="test-results/search.png")

        # Abrir producto
        product_link = page.locator("//*[@id='content']/div[3]/div/div/div[2]/div[1]/h4/a")
        product_link.click()
        page.screenshot(path="test-results/product.png")
        print("✅ Producto encontrado y abierto")

        # Añadir al carrito
        page.click("button#button-cart")
        page.screenshot(path="test-results/cart_add.png")
        print("✅ Producto añadido al carrito")

        # Ir al carrito
        page.click("text=Shopping Cart")
        page.screenshot(path="test-results/cart.png")
        print("✅ Página de carrito abierta correctamente")

        # Checkout
        page.locator("//*[@id='content']/div[3]/div[2]/a").click()
        page.screenshot(path="test-results/checkout.png")
        print("✅ Flujo de checkout iniciado correctamente")

        # Billing Details o fallback
        if page.is_visible("#input-payment-firstname"):
            page.fill("#input-payment-firstname", "Omar")
            page.fill("#input-payment-lastname", "Tester")
            page.fill("#input-payment-address-1", "Calle Principal 123")
            page.fill("#input-payment-city", "Coatepec Harinas")
            page.fill("#input-payment-postcode", "51700")
            page.select_option("#input-payment-country", label="United Kingdom")
            page.select_option("#input-payment-zone", label="Greater London")
            page.click("#button-payment-address")
        else:
            page.click("#button-payment-address")
        page.screenshot(path="test-results/billing.png")

        # Delivery Details o fallback
        if page.is_visible("#input-shipping-firstname"):
            page.fill("#input-shipping-firstname", "Omar")
            page.fill("#input-shipping-lastname", "Tester")
            page.fill("#input-shipping-address-1", "Calle Principal 123")
            page.fill("#input-shipping-city", "Coatepec Harinas")
            page.fill("#input-shipping-postcode", "51700")
            page.select_option("#input-shipping-country", label="United Kingdom")
            page.select_option("#input-shipping-zone", label="Greater London")
            page.click("#button-shipping-address")
        else:
            page.click("#button-shipping-address")
        page.screenshot(path="test-results/delivery.png")

        # Delivery Method
        if page.is_visible("input[name='shipping_method']"):
            page.check("input[name='shipping_method']")
        page.click("#button-shipping-method")
        page.screenshot(path="test-results/shipping_method.png")

        # Payment Method
        if page.is_visible("input[name='agree']"):
            page.check("input[name='agree']")
        page.click("#button-payment-method")
        page.screenshot(path="test-results/payment_method.png")

        # Confirm Order
        page.click("#button-confirm")
        page.screenshot(path="test-results/confirm.png")
        page.wait_for_selector("h1:has-text('Your Order Has Been Placed!')")
        page.screenshot(path="test-results/order_success.png")
        print("🎉 Pedido confirmado exitosamente")

        context.close()
        browser.close()
