import streamlit as st

st.title("Média Escolar")

nome = st.text_input("Nome do aluno")
n1 = st.number_input("Nota 1", 0.0, 10.0)
n2 = st.number_input("Nota 2", 0.0, 10.0)
n3 = st.number_input("Nota 3", 0.0, 10.0)

if st.button("Calcular média"):
    media = (n1 + n2 + n3) / 3
    st.write("Aluno:", nome)
    st.write(f"Média: {media:.2f}")
    if media >= 7:
        st.success("Aprovado")
    elif media >= 4:
        st.warning("Recuperação")
    else:
        st.error("Reprovado")

