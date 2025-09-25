import streamlit as st
import pandas as pd
from controllers.estudante_controller import (
    adicionar_estudante,
    listar_estudantes,
    estudante_existe,
    excluir_estudante,
)

def show():
    st.title("📚 Cadastro de Estudantes")

    # Inicializa flag de atualização
    if "update_list" not in st.session_state:
        st.session_state.update_list = False

    # Formulário de cadastro
    with st.form("cadastro_form"):
        nome = st.text_input("Nome")
        idade = st.number_input("Idade", min_value=0, max_value=100)
        curso = st.selectbox(
            "Curso", ["Administração", "Engenharia", "Matemática", "Informática"]
        )
        matricula = st.text_input("Matrícula")
        email = st.text_input("E-mail")
        sexo = st.selectbox("Sexo (opcional)", ["", "Masculino", "Feminino"], index=0)
        if sexo == "":
            sexo = None

        submitted = st.form_submit_button("Cadastrar")
        if submitted:
            if nome.strip() == "":
                st.warning("Por favor, digite o nome do estudante!")
            elif estudante_existe(nome, matricula):
                st.warning("⚠️ Estudante já cadastrado!")
            else:
                adicionar_estudante(nome, idade, curso, matricula, email, sexo)
                st.success("✅ Estudante cadastrado com sucesso!")
                st.session_state.update_list = True

    st.markdown("---")

    # Lista de estudantes
    estudantes = listar_estudantes()
    if estudantes:
        st.title("📋 Lista de Estudantes")

    # Cabeçalho da tabela
    col_nome, col_idade, col_curso, col_matricula, col_email, col_sexo, col_excluir = st.columns([2,1,2,2,2,1,1])
    col_nome.write("Nome")
    col_idade.write("Idade")
    col_curso.write("Curso")
    col_matricula.write("Matrícula")
    col_email.write("E-mail")
    col_sexo.write("Sexo")
    col_excluir.write("Ação")

    # Linhas da tabela com cores alternadas
    for i, e in enumerate(estudantes):
        cor_fundo = "#f9f9f9" if i % 2 == 0 else "#ffffff"
        cols = st.columns([2,1,2,2,2,1,1])
        with st.container():
            st.markdown(f"<div style='background-color:{cor_fundo}; padding:4px; border-radius:4px'>", unsafe_allow_html=True)
            cols[0].write(e.nome)
            cols[1].write(e.idade or "-")
            cols[2].write(e.curso or "-")
            cols[3].write(e.matricula or "-")
            cols[4].write(e.email or "-")
            cols[5].write(e.sexo or "-")
            if cols[6].button("❌", key=f"del_{e.id}"):
                excluir_estudante(e.id)
                st.session_state.update_list = True
            st.markdown("</div>", unsafe_allow_html=True)

    # Atualização da lista
    if st.session_state.update_list:
        st.session_state.update_list = False
