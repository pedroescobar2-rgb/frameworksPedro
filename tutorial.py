import streamlit as st

# Título principal (alterado conforme a Atividade)
st.title("Meu Site Pessoal")
st.write("Bem-vindo à minha primeira página Web!")

# Seção Sobre mim
st.header("Sobre mim")
st.write("Meu nome é Ana.")
st.write("Sou estudante de Informática.")
st.write("Gosto de tecnologia e programação.")

# Seção Meus Hobbies (adicionada conforme a Atividade)
st.header("Meus Hobbies")
st.write("1. Ler livros de ficção")
st.write("2. Jogar videogame")
st.write("3. Ouvir música")

# Seção Minha imagem
st.header("Minha imagem")
st.image("foto.png", width=250)

# Seção Interatividade
st.header("Interatividade")
nome = st.text_input("Qual é o seu nome?")
if nome:
    st.write("Olá,", nome)

# Verificador de idade (adicionado conforme a Atividade)
idade = st.number_input("Digite sua idade:", min_value=0, max_value=120, step=1)
if st.button("Verificar idade"):
    if idade >= 18:
        st.success("Você é maior de idade!")
    else:
        st.warning("Você é menor de idade!")

# Seção Entre em contato
st.header("Entre em contato")
mensagem = st.text_area("Digite sua mensagem:")
if st.button("Enviar mensagem"):
    if mensagem:
        st.success("Mensagem registrada na página!")
        st.write("Mensagem:", mensagem)
    else:
        st.warning("Digite uma mensagem antes de enviar.")