from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# Configuración obligatoria para Codespaces (Sin Monitor)
options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

# Inicialización
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

try:
    print("Conectando con Python.org...")
    driver.get("https://www.python.org")
    
    # Tomar una captura para confirmar que funciona
    driver.save_screenshot("resultado_practica.png")
    
    print(f"Éxito. Título: {driver.title}")
    print("Se ha guardado 'resultado_practica.png' en tu carpeta.")
finally:
    driver.quit()