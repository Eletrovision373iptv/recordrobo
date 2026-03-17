import re
import os
from playwright.sync_api import sync_playwright

CANAIS_ALVO = {
    "Record Nacional": "https://www.recordplus.com/Live/LiveEvent/180?groupId=7",
    "Record News": "https://www.recordplus.com/Live/LiveEvent/191?groupId=10",
    "NDTV": "https://www.recordplus.com/Live/LiveEvent/606?groupId=47",
    "RIC TV": "https://www.recordplus.com/Live/LiveEvent/607?groupId=51",
    "TV Cidade": "https://www.recordplus.com/Live/LiveEvent/610?groupId=50"
}

PERFIL_DIR = os.path.join(os.getcwd(), "perfil_bot")

def capturar_tudo():
    print(f"======================================================")
    print(f"   ATUALIZADOR ELETROVISION - ESTABILIDADE 2.0")
    print(f"======================================================")
    
    resultados = []

    with sync_playwright() as p:
        browser_context = p.chromium.launch_persistent_context(
            PERFIL_DIR,
            headless=False, 
            args=["--mute-audio", "--no-sandbox"],
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
        )
        
        for nome, url in CANAIS_ALVO.items():
            try:
                print(f"[PROCESSANDO] {nome}...", end=" ", flush=True)
                page = browser_context.new_page()
                link_detectado = None

                def interceptar(request):
                    nonlocal link_detectado
                    if ".m3u8" in request.url and "akamaized" in request.url and "hdntl" in request.url:
                        link_detectado = request.url

                page.on("request", interceptar)
                page.goto(url, wait_until="domcontentloaded", timeout=60000)
                
                # Espera 5s e limpa a tela antes de clicar
                page.wait_for_timeout(5000)
                page.evaluate("() => { document.querySelectorAll('.modal, .overlay, [class*=\"cookie\"]').forEach(el => el.remove()); }")
                page.mouse.click(640, 360)
                
                for i in range(50):
                    if link_detectado: break
                    page.wait_for_timeout(1000)
                    if i == 25: page.mouse.click(640, 360)

                if link_detectado:
                    print(f" [OK]")
                    resultados.append({"nome": nome, "url": link_detectado})
                else:
                    print(f" [FALHA]")
                
                page.close()
            except:
                print(f" [ERRO]")

        browser_context.close()

    if resultados:
        with open("record_afiliadas.m3u", "w", encoding="utf-8") as f:
            f.write("#EXTM3U\n")
            for item in resultados:
                f.write(f"#EXTINF:-1 tvg-logo='https://www.recordplus.com/favicon.ico', {item['nome']}\n")
                f.write(f"{item['url']}\n")
        return True
    return False

if __name__ == "__main__":
    capturar_tudo()