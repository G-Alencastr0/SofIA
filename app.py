import streamlit as st
from utils.db import init_db
from utils.style import aplicar_estilo
from views import cadastro, conteudo, dashboard, documentos
from views.login import show_login

# Inicializa banco
init_db()
aplicar_estilo()

st.markdown("<h1 style='text-align: center; font-size: 60px;'>SofIA 💡</h1>", unsafe_allow_html=True)
st.markdown("---")

# Inicializa login
if "logado" not in st.session_state:
    st.session_state.logado = False
    st.session_state.usuario = None

if not st.session_state.logado:
    show_login()

else:
    # Menu
    st.sidebar.title("📌 Menu")
    st.sidebar.write(f"👋 Olá, {st.session_state.usuario}!")

    opcao = st.sidebar.radio("Navegação", ["Cadastro","Dashboard", "Conteúdo","Documentos"])

    if opcao == "Cadastro":
        cadastro.show()
    elif opcao == "Conteúdo":
        conteudo.show()
    elif opcao == "Dashboard":
        dashboard.show()
    elif opcao == "Documentos":
        documentos.show()

    # Logout
    if st.sidebar.button("Logout"):
        st.session_state.logado = False
        st.session_state.usuario = None
        st.session_state._logout_rerun = not st.session_state.get("_logout_rerun", False)    
