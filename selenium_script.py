from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import json

try:
    with open('credenciais.json', 'r', encoding='utf-8') as arquivo:
        credenciais = json.load(arquivo)
        USUARIO = credenciais['usuario']
        SENHA = credenciais['senha']
    print("✅ Credenciais carregadas com segurança do arquivo JSON.")
except FileNotFoundError:
    print("❌ ERRO: O arquivo 'credenciais.json' não foi encontrado na mesma pasta do script.")
    exit()
except KeyError:
    print("❌ ERRO: O formato do arquivo JSON está incorreto. Use as chaves 'usuario' e 'senha'.")
    exit()

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("detach", True) 

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
wait = WebDriverWait(driver, 15)

try:
    print("Acessando a tela de login do Grafana...")
    driver.get("http://192.168.10.100:3000/login") 

    print("Digitando as credenciais do seu usuário...")
    wait.until(EC.element_to_be_clickable((By.NAME, "user"))).send_keys(USUARIO)
    wait.until(EC.element_to_be_clickable((By.NAME, "password"))).send_keys(SENHA)

    driver.find_element(By.NAME, "password").send_keys(Keys.RETURN)
    print("✅ Login processado com sucesso!")
    
    time.sleep(3) 

    print("Redirecionando para o seu Dashboard de Disponibilidade...")
    url_dashboard = "http://192.168.10.100:3000/playlists"
    
    driver.get(url_dashboard)
    
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".react-grid-layout, .panel-container")))
    print("✅ Dashboard carregado com sucesso!")
    
    time.sleep(3)

    nivel_do_zoom = 1.2  
    driver.execute_script(f"document.body.style.zoom='{nivel_do_zoom}'")
    print(f"✅ Zoom aplicado para {int(nivel_do_zoom * 100)}%")

    body = driver.find_element(By.TAG_NAME, 'body')
    body.send_keys(Keys.F11)
    print("✅ Modo tela cheia (F11) ativado.")

    print("\n🚀 Automação de TV finalizada com sucesso! O painel está rodando limpo.")

except Exception as e:
    print(f"\n❌ Ocorreu um erro durante a execução.")
    print("Verifique se as credenciais no JSON estão corretas ou se a rede local está estável.")
    print(f"Detalhes técnicos:\n{e}")