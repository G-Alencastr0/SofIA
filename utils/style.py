import streamlit as st

def aplicar_estilo():
    st.markdown("""
        <style>
            
            /* Barra lateral */
            [data-testid="stSidebar"] {
                background-color: #B0E2FF;
            }

            /* Título da sidebar */
            [data-testid="stSidebar"] h2 {
                color: #444444;
            }

            /* Botões */
            .stButton>button {
                background-color: #E34234;/* cor do botão */
                color: white;               /* cor do texto */
                border-radius: 8px;         /* bordas arredondadas */
                padding: 8px 20px;
                font-weight: bold;
                border: none;
            }

            /* Hover dos botões */
            .stButton>button:hover {
                background-color: #F08080;

            </style>
            """,
            unsafe_allow_html=True
        )
