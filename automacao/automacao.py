import time
from playwright.sync_api import sync_playwright

def rodar_automacao():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(ignore_https_errors=True)
        page = context.new_page()

        try:
            # -----------------------------------------------------------
            # INÍCIO DA AUTOMAÇÃO DE LOGIN (COM SELETORES CORRIGIDOS)
            # -----------------------------------------------------------

            # 1. Navega para o site
            site_para_visitar = "https://gpk-web1.gpk.local/bms/bms.php"
            print(f"Navegando para {site_para_visitar}...")
            page.goto(site_para_visitar)
            
            page.wait_for_load_state("networkidle")
            print("Página carregada.")

            # 2. Preenche o usuário (usando page.locator)
            print("Preenchendo usuário...")
            # COLOQUE SEU USUÁRIO ABAIXO (aqui já está o seu)
            page.locator('[name="user"]').fill("matheus.dias")

            # 3. Preenche a senha (usando page.locator)
            print("Preenchendo senha...")
            # COLOQUE SUA SENHA ABAIXO
            page.locator('[name="pass"]').fill("Gpk2023!@#$") # <-- TROQUE AQUI

            # 4. Clica no botão de login (get_by_role está correto)
            print("Clicando no botão 'Acessar'...")
            page.get_by_role("button", name="Acessar").click()
            
            # -----------------------------------------------------------
            # FIM DA AUTOMAÇÃO DE LOGIN
            # -----------------------------------------------------------
            
            print("Esperando página carregar após o login...")
            page.wait_for_load_state("networkidle") 
            
            # 5. Tira um print da tela DEPOIS de logar
            print("Tirando screenshot da página logada...")
            page.screenshot(path="screenshot_logado.png")
            print("Screenshot salva como screenshot_logado.png")

            print("SUCESSO: Automação concluída.")

        except Exception as e:
            # Se der erro, tira um print e mostra o erro
            print(f"ERRO: A automação falhou.")
            page.screenshot(path="erro.png")
            print(f"Screenshot de erro salvo como erro.png")
            print(f"Detalhe do erro: {e}")
            raise e
        
        finally:
            # Fecha tudo
            context.close()
            browser.close()
            print("Navegador fechado.")

# Isso permite que o script seja executado
if __name__ == "__main__":
    rodar_automacao()