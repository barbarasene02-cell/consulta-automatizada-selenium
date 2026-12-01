# Consulta automatizada com Selenium

Script em Python que automatiza a consulta de CPF em uma página HTML local de treinamento, usando Selenium WebDriver.


## O que o script faz

1. Abre o arquivo local `consulta_cpf.html` no Chrome.
2. Preenche o campo de busca com um CPF de teste.
3. Clica no botão **Consultar**.
4. Aguarda o resultado aparecer na tela com `WebDriverWait`, sem usar tempo fixo (`time.sleep`).
5. Captura o resultado exibido e o imprime no terminal.

## Tecnologias

- Python 3
- Selenium
- Google Chrome

## Estrutura do projeto

```
.
├── consulta_selenium.py   # script de automação
├── consulta_cpf.html      # página de treinamento fornecida na atividade
├── requirements.txt       # dependências do projeto
└── README.md
```
