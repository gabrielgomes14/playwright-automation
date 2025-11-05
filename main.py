# main.py
import time
import os
from playwright.sync_api import sync_playwright

# --- Lista de sites para capturar ---
SITES_PARA_CAPTURAR = [
    {
        "nome": "google",
        "url": "https://www.google.com"
    },
    {
        "nome": "ecarfleet",
        "url": "https://ecarfleet.com.br/"
    },
    {
        "nome": "grupoecar",
        "url": "https://www.grupoecar.com.br/"
    }
]

PASTA_SCREENSHOTS = "screenshots"
TEMPO_ESPERA = 3 # Um tempo maior para garantir que sites mais complexos carreguem

# ------------------------------------

def run():
    # Garante que a pasta de screenshots exista
    os.makedirs(PASTA_SCREENSHOTS, exist_ok=True)

    with sync_playwright() as p:
        print("Iniciando navegador Chromium...")
        browser = p.chromium.launch(headless=True, args=['--no-sandbox'])
        page = browser.new_page()

        for site in SITES_PARA_CAPTURAR:
            nome = site["nome"]
            url = site["url"]
            
            try:
                print(f"Navegando para: {url}...")
                
                # --- CORREÇÃO APLICADA AQUI ---
                # O parâmetro correto é 'wait_until' (com underscore)
                page.goto(url, wait_until="networkidle", timeout=30000)
                
                # Espera extra para garantir que animações/JS terminem
                time.sleep(TEMPO_ESPERA)
                
                nome_arquivo = f"{nome}.png"
                caminho_arquivo = os.path.join(PASTA_SCREENSHOTS, nome_arquivo)
                
                # Tira o screenshot da página inteira
                page.screenshot(path=caminho_arquivo, full_page=True)
                
                print(f"Screenshot salvo em: {caminho_arquivo}")

            except Exception as e:
                print(f"ERRO ao capturar '{url}': {e}")
                print("Continuando para o próximo site...")

        print("Fechando navegador...")
        browser.close()
        print("Automação concluída.")

if __name__ == "__main__":
    run()