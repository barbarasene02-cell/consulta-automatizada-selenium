from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Localiza o arquivo HTML que está na mesma pasta deste script.
arquivo_html = Path(__file__).with_name("consulta_cpf.html").resolve().as_uri()

# CPF fictício disponível no arquivo HTML.
cpf_teste = "11111111111"

# Abre o navegador Chrome.
driver = webdriver.Chrome()

try:
    driver.get(arquivo_html)

    # Encontra o campo de CPF, preenche e clica em Consultar.
    campo_cpf = driver.find_element(By.ID, "cpf")
    campo_cpf.send_keys(cpf_teste)

    botao_consultar = driver.find_element(By.ID, "consultar")
    botao_consultar.click()

    # Aguarda o resultado substituir a mensagem "Consultando...".
    espera = WebDriverWait(driver, 10)
    resultado = espera.until(
        EC.visibility_of_element_located((By.ID, "registro"))
    )

    print("Resultado da consulta:")
    print(resultado.text)

finally:
    # Fecha o navegador ao terminar, mesmo se ocorrer algum erro.
    driver.quit()
