from utils.helpers import login

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

# ==========================================
# Automatización de Login
# ==========================================

def test_login(driver):

    login(driver, "standard_user", "secret_sauce")

    wait = WebDriverWait(driver, 10)
    
    # Validaciones de criterios mínimos

    wait.until(EC.url_contains("/inventory.html"))
    assert "/inventory.html" in driver.current_url, "No se redirigió a la página de inventario"

    header_title = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "title"))).text
    assert header_title == "Products", "El texto del encabezado no es 'Products'"

    logo_text = driver.find_element(By.CLASS_NAME, "app_logo").text
    assert logo_text == "Swag Labs", "El logo de la app no dice 'Swag Labs'"

# ==========================================
# Navegación y Verificación del Catálogo
# ==========================================

def test_catalogo_productos(driver):
        
    login(driver, "standard_user", "secret_sauce")

    wait = WebDriverWait(driver, 10)

#  Valida título de la pestaña
    assert "Swag Labs" in driver.title, "El título de la página del navegador es incorrecto"
    
#  Valida presencia de productos (al menos uno)
    productos = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item")))
    assert len(productos) > 0, "No se encontraron productos visibles en la tienda"
    
#  Lista nombre/precio del primero
    primer_producto = productos[0]
    nombre_prod = primer_producto.find_element(By.CLASS_NAME, "inventory_item_name").text
    precio_prod = primer_producto.find_element(By.CLASS_NAME, "inventory_item_price").text
    print(f"\n[INFO] Primer producto listado: {nombre_prod} - Precio: {precio_prod}")
    assert nombre_prod != "", "El nombre del primer producto está vacío"
    assert precio_prod != "", "El precio del primer producto está vacío"
    
#  Validar elementos importantes (menú hamburguesa y filtros)
    menu_presente = driver.find_element(By.ID, "react-burger-menu-btn").is_displayed()
    filtro_presente = driver.find_element(By.CLASS_NAME, "product_sort_container").is_displayed()
    assert menu_presente, "El botón de menú no está visible"
    assert filtro_presente, "El contenedor de filtros no está visible"

# ==========================================
# Test Flujo de Carrito
# ==========================================

def test_agregar_al_carrito(driver):
    login(driver, "standard_user", "secret_sauce")

    wait = WebDriverWait(driver, 10)

   # Buscar el primer producto e identificar su nombre y botón de agregar
    primer_producto = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item")))[0]
    nombre_esperado = primer_producto.find_element(By.CLASS_NAME, "inventory_item_name").text
    btn_agregar = primer_producto.find_element(By.XPATH, ".//button[contains(@data-test, 'add-to-cart')]")
    
    # Criterio: Añadir producto al carrito
    btn_agregar.click()
    
    # Criterio: Verificar que el contador se incremente correctamente (debe ser '1')
    badge_carrito = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))
    assert badge_carrito.text == "1", f"El contador del carrito muestra {badge_carrito.text} en vez de 1"
    
    # Criterio: Navegar al carrito
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    wait.until(EC.url_contains("/cart.html"))
    
    # Criterio: Comprobar que el producto añadido aparezca correctamente en el carrito
    nombre_en_carrito = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "inventory_item_name"))).text
    assert nombre_en_carrito == nombre_esperado, f"El producto en el carrito ({nombre_en_carrito}) no coincide con el agregado ({nombre_esperado})" 
