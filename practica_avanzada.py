from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
# IMPORTANTE: Nueva importación para manejar el error de elemento obsoleto
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from webdriver_manager.chrome import ChromeDriverManager
import time

# 1. Configuración del Navegador (Optimizado para GitHub Codespaces)
chrome_options = Options()
chrome_options.add_argument("--headless") 
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--window-size=1920,1080")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()), 
    options=chrome_options
)

try:
    print("🚀 Iniciando navegación a Wikipedia...")
    driver.get("https://es.wikipedia.org")

    # 2. Configurar espera explícita (15 segundos)
    wait = WebDriverWait(driver, 15)
    
    print("🔍 Buscando e interactuando con el cuadro de búsqueda...")
    
    # Técnica de Arquitecto: Encadenamos la búsqueda y la acción para evitar que el DOM cambie en medio
    # Si el elemento se vuelve 'stale', el wait.until lo encontrará de nuevo automáticamente
    tema = "Arquitectura de software"
    
    input_busqueda = wait.until(EC.element_to_be_clickable((By.NAME, "search")))
    input_busqueda.clear()
    input_busqueda.send_keys(tema + Keys.ENTER)
    
    print(f"✍️ Búsqueda enviada: {tema}")

    # 3. Esperar el título del artículo
    print("⏳ Esperando carga de resultados...")
    titulo_elemento = wait.until(EC.presence_of_element_located((By.ID, "firstHeading")))
    print(f"✅ Éxito. Llegamos a: {titulo_elemento.text}")

    # 4. Extraer el primer párrafo informativo
    # Usamos un selector que salte tablas y cajas de avisos (común en Wikipedia)
    parrafos = driver.find_elements(By.CSS_SELECTOR, "#mw-content-text .mw-parser-output > p")
    
    resumen = ""
    for p in parrafos:
        if len(p.text.strip()) > 20: # Filtramos párrafos vacíos o muy cortos
            resumen = p.text
            break

    print("\n--- CONTENIDO EXTRAÍDO ---")
    print(resumen[:350] + "...") 
    print("--------------------------\n")

    # 5. Captura de pantalla final
    driver.save_screenshot("resultado_wikipedia_corregido.png")
    print("📸 Evidencia guardada como 'resultado_wikipedia_corregido.png'")

except StaleElementReferenceException:
    print("⚠️ Error de sincronización (Stale Element). Intenta ejecutar el script de nuevo.")
except Exception as e:
    print(f"❌ Error inesperado: {type(e).__name__}")
    print(f"📝 Detalles: {e}")
    driver.save_screenshot("error_final.png")

finally:
    driver.quit()
    print("🏁 Sesión cerrada.")