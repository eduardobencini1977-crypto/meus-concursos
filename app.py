import streamlit as st
import requests
from bs4 import BeautifulSoup

# Configuração da página para ficar bonita e organizada
st.set_page_config(page_title="Radar de Concursos - Vale", page_icon="🔍", layout="centered")

def buscar_pci(termo):
    url = f"https://www.pciconcursos.com.br/pesquisa/?q={termo}"
    headers = {'User-Agent': 'Mozilla/5.0'}
    resultados = []
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        for item in soup.find_all('div', class_='ca'):
            link_tag = item.find('a')
            if link_tag:
                titulo = link_tag.text.strip()
                link = link_tag['href']
                if termo.lower() in titulo.lower():
                    resultados.append({'titulo': titulo, 'link': link})
        return resultados
    except:
        return []

# --- INTERFACE DO SITE ---
st.title("🔍 Concursos: Jacareí & São José dos Campos")
st.markdown("Este site busca editais abertos e previstos para a nossa região.")

# Seção de Notícias Fixas (Previsões)
st.header("📢 Previsões para 2026")
col1, col2 = st.columns(2)

with col1:
    st.info("**Prefeitura de Jacareí**\n\nEdital previsto para Janeiro/2026.")
    st.info("**Prefeitura de SJC**\n\nConcurso para Professores (FGV) em breve.")

with col2:
    st.warning("**Petrobras/INSS**\n\nExpectativa de novos editais nacionais.")
    st.warning("**Banco do Brasil**\n\nEstudos para novo concurso em 2026.")

st.divider()

# Busca em tempo real no PCI
st.header("✅ Editais Abertos (PCI Concursos)")

if st.button('Atualizar Busca Agora'):
    with st.spinner('Procurando editais...'):
        res_jac = buscar_pci("Jacarei")
        res_sjc = buscar_pci("Sao Jose dos Campos")
        todos = res_jac + res_sjc
        
        # Remove duplicados
        vistos = set()
        lista_final = []
        for d in todos:
            if d['link'] not in vistos:
                lista_final.append(d)
                vistos.add(d['link'])

        if not lista_final:
            st.error("Nenhum edital específico encontrado no momento.")
        else:
            for item in lista_final:
                with st.expander(f"📍 {item['titulo']}"):
                    st.write(f"Link do edital: [Clique aqui para abrir]({item['link']})")
else:
    st.write("Clique no botão acima para carregar as vagas atuais.")

st.caption("Site criado para facilitar o acesso à informação de concursos na região.")