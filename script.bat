@echo off
echo ===================================================
echo   Aguardando a rede iniciar para abrir o Grafana...
echo ===================================================
:: Vai direto na pasta onde está o arquivo
cd "ROTA SCRIPT PYTHON"
:: Espera 10 segundos para dar tempo do Wi-Fi/Rede conectar
timeout /t 10

:: Executa o script Python (ajuste o nome do arquivo .py se mudou)
python "selenium_script.py"

pause