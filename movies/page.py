import pandas as pd
import streamlit as st
from st_aggrid import AgGrid

movies = [
    {
        'id': 1,
        'name': 'Titanic'
    },
    {
        'id': 2,
        'name': 'Os Mercenários'
    },
    {
        'id': 3,
        'name': 'De Volta Para o Futuro'
    },
]

def show_movies():
    st.write('Lista de Filmes:')

    AgGrid(
        pd.DataFrame(movies),
        reload_data=True,
        key='actors_grid',
        )

    st.title('Cadastrar Novo Filme')
    name = st.text_input('Nome do Filme')
    if st.button('Cadastrar'):
        st.success(f'Filme "{name}" cadastrado(a) com sucesso!')
