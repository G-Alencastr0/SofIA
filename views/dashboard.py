import streamlit as st
import matplotlib.pyplot as plt
from controllers.estudante_controller import listar_estudantes

def show():
    st.title("📊 Dashboard Estudantil")
    st.write("Relatórios e estatísticas dos cursos e alunos.")
    estudantes = listar_estudantes()

    if not estudantes:
        st.info("Nenhum estudante cadastrado ainda.")
        return
    
    # Filtros
    st.sidebar.header("Filtros")
    cursos = list(set([e.curso for e in estudantes if e.curso]))
    sexos = list(set([e.sexo for e in estudantes if e.sexo]))

    curso_filtro = st.sidebar.multiselect("Curso", cursos, default=cursos)
    sexo_filtro = st.sidebar.multiselect("Sexo", sexos, default=sexos)
    faixa_filtro = st.sidebar.selectbox("Faixa Etária", ["Todas", "18-25", "26-35", "36+"])

    # Aplicando filtros
    dados_filtrados = [
        e for e in estudantes
        if (not curso_filtro or e.curso in curso_filtro)
        and (not sexo_filtro or e.sexo in sexo_filtro)
    ]

    if faixa_filtro != "Todas":
        if faixa_filtro == "18-25":
            dados_filtrados = [e for e in dados_filtrados if e.idade and 18 <= e.idade <= 25]
        elif faixa_filtro == "26-35":
            dados_filtrados = [e for e in dados_filtrados if e.idade and 26 <= e.idade <= 35]
        elif faixa_filtro == "36+":
            dados_filtrados = [e for e in dados_filtrados if e.idade and e.idade >= 36]

    # Gráficos
    st.markdown("<h3 style='text-align: center;'>Distribuição por Curso</h3>", unsafe_allow_html=True)
    cursos_count = {}
    for e in dados_filtrados:
        if e.curso:
            cursos_count[e.curso] = cursos_count.get(e.curso, 0) + 1

    if cursos_count:
        fig, ax = plt.subplots()
        ax.bar(cursos_count.keys(), cursos_count.values(), color="skyblue")
        ax.set_ylabel("Quantidade")
        ax.set_xlabel("Curso")
        st.pyplot(fig)
    else:
        st.write("Nenhum dado para cursos.")

    st.markdown("---")     

    st.markdown("<h3 style='text-align: center;'>Distribuição por Sexo</h3>", unsafe_allow_html=True)
    sexos_count = {}
    for e in dados_filtrados:
        if e.sexo:
            sexos_count[e.sexo] = sexos_count.get(e.sexo, 0) + 1

    if sexos_count:
        fig, ax = plt.subplots()
        cores = ["skyblue", "orange"]
        ax.pie(sexos_count.values(), labels=sexos_count.keys(), autopct='%1.1f%%', colors=cores[:len(sexos_count)])
        st.pyplot(fig)
    else:
        st.write("Nenhum dado para sexo.")

    st.markdown("---")    

    st.markdown("<h3 style='text-align: center;'>Distribuição por Faixa Etária</h3>", unsafe_allow_html=True)
    faixas = {"18-25": 0, "26-35": 0, "36+": 0}
    for e in dados_filtrados:
        if e.idade:
            if 18 <= e.idade <= 25:
                faixas["18-25"] += 1
            elif 26 <= e.idade <= 35:
                faixas["26-35"] += 1
            elif e.idade >= 36:
                faixas["36+"] += 1

    if any(faixas.values()):
        fig, ax = plt.subplots()
        ax.bar(faixas.keys(), faixas.values(), color="orange")
        ax.set_ylabel("Quantidade")
        ax.set_xlabel("Faixa Etária")
        st.pyplot(fig)
    else:
        st.write("Nenhum dado para faixas etárias.")
