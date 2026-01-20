import json
import hashlib
import time
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ==============================================================================
# 1. CONFIGURAÇÃO (Ajustada para Sites do Governo)
# ==============================================================================
def configurar_driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    # Sites do governo BA muitas vezes têm erro de certificado SSL, isso ignora:
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--allow-running-insecure-content")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    return webdriver.Chrome(options=options)

def gerar_hash(texto_unico):
    return hashlib.md5(texto_unico.encode('utf-8')).hexdigest()

# ==============================================================================
# 2. FONTE OFICIAL 1: PORTAL DO SERVIDOR (CONCURSOS)
# ==============================================================================
def crawler_portal_servidor_concursos(driver):
    resultados = []
    url = "http://www.portaldoservidor.ba.gov.br/concursos-publicos/em-andamento"
    print(f"Acessando: {url}...") # Log para debug
    
    try:
        driver.get(url)
        # O site do governo é lento, espera explícita
        time.sleep(5) 
        
        # Pega a lista de links na área de conteúdo
        # Geralmente ficam dentro de .view-content ou links soltos
        links = driver.find_elements(By.CSS_SELECTOR, "#block-system-main a")
        
        for el in links:
            try:
                texto = el.text.strip()
                link = el.get_attribute("href")
                
                # Filtra links vazios ou de menu
                if link and len(texto) > 10 and "node" in link:
                    item = {
                        "id_hash": gerar_hash("GOVBA_CONC" + link),
                        "titulo_resumido": texto,
                        "link_url": link,
                        "data_publicacao": datetime.now().strftime("%Y-%m-%d"),
                        "fonte_origem": "Portal do Servidor BA (Oficial)",
                        "orgao_entidade": "Governo BA",
                        "conteudo_ia": f"Edital/Aviso Oficial: {texto}",
                        "tipo_evento": "Concurso Público"
                    }
                    resultados.append(item)
            except:
                continue
    except Exception as e:
        # Sites do governo caem muito, passamos silenciosamente
        pass
    return resultados

# ==============================================================================
# 3. FONTE OFICIAL 2: PORTAL DO SERVIDOR (REDA / PROCESSO SELETIVO)
# ==============================================================================
def crawler_portal_servidor_reda(driver):
    resultados = []
    url = "http://www.portaldoservidor.ba.gov.br/processos-seletivos/em-andamento"
    print(f"Acessando: {url}...")
    
    try:
        driver.get(url)
        time.sleep(5)
        
        links = driver.find_elements(By.CSS_SELECTOR, "#block-system-main a")
        
        for el in links:
            try:
                texto = el.text.strip()
                link = el.get_attribute("href")
                
                if link and len(texto) > 10 and "node" in link:
                    item = {
                        "id_hash": gerar_hash("GOVBA_REDA" + link),
                        "titulo_resumido": f"[REDA] {texto}",
                        "link_url": link,
                        "data_publicacao": datetime.now().strftime("%Y-%m-%d"),
                        "fonte_origem": "Portal do Servidor BA (REDA)",
                        "orgao_entidade": "Governo BA",
                        "conteudo_ia": f"Processo Seletivo Simplificado (REDA): {texto}",
                        "tipo_evento": "Processo Seletivo"
                    }
                    resultados.append(item)
            except:
                continue
    except Exception:
        pass
    return resultados

# ==============================================================================
# 4. FONTE OFICIAL 3: SAEB (NOTÍCIAS/ATOS)
# ==============================================================================
def crawler_saeb_noticias(driver):
    resultados = []
    # A SAEB publica notícias sobre nomeações aqui
    url = "http://www.saeb.ba.gov.br/"
    print(f"Acessando: {url}...")
    
    try:
        driver.get(url)
        time.sleep(5)
        
        # Pega manchetes de notícias
        noticias = driver.find_elements(By.CSS_SELECTOR, ".noticias-lista a, .manchete a")
        
        for el in noticias:
            try:
                texto = el.text.strip()
                link = el.get_attribute("href")
                
                # Palavras-chave importantes para quem quer ser nomeado
                palavras_chave = ["concurso", "processo seletivo", "nomeação", "resultado", "convocação", "diário oficial"]
                
                # Verifica se alguma palavra chave está no texto (maiusculo ou minusculo)
                if link and any(palavra in texto.lower() for palavra in palavras_chave):
                    item = {
                        "id_hash": gerar_hash("SAEB" + link),
                        "titulo_resumido": f"[NOTÍCIA] {texto}",
                        "link_url": link,
                        "data_publicacao": datetime.now().strftime("%Y-%m-%d"),
                        "fonte_origem": "SAEB Notícias",
                        "orgao_entidade": "SAEB",
                        "conteudo_ia": f"Notícia oficial SAEB: {texto}",
                        "tipo_evento": "Notícia Oficial"
                    }
                    resultados.append(item)
            except:
                continue
    except Exception:
        pass
    return resultados

# ==============================================================================
# EXECUTOR
# ==============================================================================
if __name__ == "__main__":
    driver = configurar_driver()
    lista_final = []
    
    try:
        # Site 1
        lista_final.extend(crawler_portal_servidor_concursos(driver))
        time.sleep(2)
        
        # Site 2
        lista_final.extend(crawler_portal_servidor_reda(driver))
        time.sleep(2)
        
        # Site 3
        lista_final.extend(crawler_saeb_noticias(driver))
        
    except Exception as e:
        pass
    finally:
        driver.quit()
    
    # Imprime JSON Final
    print(json.dumps(lista_final, ensure_ascii=False))