import streamlit as st

st.title("Minha primeira aplicação")

nome = st.text_input("Digite seu nome:")
if nome:
    st.write("Olá,", nome)

idade = st.number_input("Digite sua idade:", min_value=0, max_value=120)

curso = st.selectbox(
    "Escolha seu curso:",
    ["Informática", "Agricultura", "Administração"]
)

if st.button("Exibir dados"):
    st.write("Nome:", nome)
    st.write("Idade:", idade)
    st.write("Curso:", curso)
    if idade < 18:
        st.write("Você é menor de idade")
    else:
        st.write("Você é maior de idade")