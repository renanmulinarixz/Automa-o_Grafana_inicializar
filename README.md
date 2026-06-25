# Automação de Inicialização e Exibição do Grafana (Kiosk/TV Mode)

Este projeto foi desenvolvido para automatizar a abertura, login e formatação visual de dashboards e playlists do Grafana. Ele foi planejado especificamente para rodar de forma autônoma em centrais de monitoramento (NOC), computadores de monitoramento e TVs corporativas.

---

## 🛠️ Stack Tecnológica

* **Linguagem:** Python 3.x
* **Biblioteca Principal:** Selenium WebDriver (para emulação e controle do navegador)
* **Gerenciador de Driver:** `webdriver-manager` (automação do download do ChromeDriver)
* **Interface Operacional:** Script em lote Windows (`.bat`)

---

## 📂 Estrutura de Arquivos

Para que a automação funcione corretamente, a estrutura do diretório precisa conter três arquivos essenciais **obrigatoriamente na mesma pasta**:

```text
📂 seu-diretorio/
├── 📄 selenium_script.py  (Código fonte da automação)
├── 📄 credenciais.json    (Arquivo com dados de autenticação)
└── 📄 script.bat          (Iniciador rápido do Windows)
