import streamlit as st
from utils.style import aplicar_estilo
from controllers.usuario_controller import validar_login

aplicar_estilo()

def show_login():
    st.title("🔐 Login")
    st.write("Insira seu usuário e senha abaixo: ")

    usuario = st.text_input("Usuário")
    senha = st.text_input("Senha", type="password")

    # Colunas dos botões
    col1, col2 = st.columns([3,1])

    with col1:
        if st.button("Entrar"):
            usuario_obj = validar_login(usuario, senha)
            if usuario_obj:
                st.session_state.logado = True
                st.session_state.usuario = usuario_obj.usuario
                st.success(f"Login realizado com sucesso. Bem-vindo(a), {usuario_obj.usuario}!")
                st.info("Clique no botão abaixo para acessar o app")
            else:
                st.error("Usuário ou senha incorretos!")

    with col2:
        if st.button("Esqueceu a senha?"):
            st.info("Função de recuperação de senha ainda não implementada.")

    # Botão Continuar
    if st.session_state.get("logado", False):
        if st.button("Continuar"):
            pass
