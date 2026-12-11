import streamlit as st

st.set_page_config(page_title="Portfólio - Estudante de TI", page_icon="💻", layout="centered")

st.title("💻 Portfólio Tech - Lucas Andrade")
st.subheader("Bem-vindo(a) ao meu espaço digital! Explore minha jornada na Tecnologia da Informação.")

st.divider()

st.header("Sobre mim")

col_texto, col_imagem = st.columns([2, 1])

with col_texto:
    st.write(
        "Olá! Meu nome é Pedro Escobar e sou um estudante do ifmspp. "
        "Hoje eu dedico meu tempo aos estudos"
        "podemos criar soluções digitais que facilitem o dia a dia das pessoas. "
        "Tenho grande interesse por video games"
        "Nos meus momentos livres gosto de jogar video game"
    )

with col_imagem:
    st.image(
        "https://images.unsplash.com/photo-1517694712202-14dd9538aa97?w=500",
        caption="Desenvolvimento e Tecnologia",
        use_container_width=True
    )

st.divider()

st.header("Minha formação")

st.markdown("""
* **Curso:** Técnico em Informática
* **Instituição de Ensino:** Instituto Federal de Mato Grosso do Sul (IFMS)
* **Período atual:** 3º Semestre (2º Ano)
""")

st.write("**Disciplinas favoritas:**")
st.markdown("""
1. Matemática
2. História
3. Ingles Tecnico
4. Redes de Computadores
""")

st.divider()

st.header("Minhas habilidades")
st.markdown("""
Eu sou bom no CS2, Fortnite e GTA V, eu gosto de jogar jogos eletronicos, gostaria de trabalhar na area de informatica.
""")

col_hab, col_hob = st.columns(2)

st.divider()

st.header("Conheça o visitante")
st.write("Preencha os campos abaixo para interagirmos:")

nome_visitante = st.text_input("Digite seu nome:")
idade_visitante = st.number_input("Informe sua idade:", min_value=0, max_value=120, step=1)
curso_interesse = st.selectbox(
    "Qual curso ou área mais desperta seu interesse?",
    ["Técnico em Informática", "Análise e Desenvolvimento de Sistemas", "Engenharia de Software", "Ciência de Dados"]
)
mensagem_visitante = st.text_area("Deixe uma mensagem ou feedback sobre o portfólio:")

if st.button("Exibir informações"):
    if nome_visitante.strip() == "":
        st.warning("Por favor, digite seu nome antes de exibir as informações.")
    else:
        st.success("Dados registrados com sucesso!")
        st.write(f"**Nome do visitante:** {nome_visitante}")
        st.write(f"**Idade:** {idade_visitante} anos")
        st.write(f"**Curso de interesse:** {curso_interesse}")
        st.write(f"**Mensagem:** {mensagem_visitante if mensagem_visitante else 'Nenhuma mensagem digitada.'}")
        
        if idade_visitante >= 18:
            st.info("Status: O visitante é **maior de idade**.")
        else:
            st.info("Status: O visitante é **menor de idade**.")

st.divider()

st.header("Calculadora")
st.write("Realize operações matemáticas básicas abaixo:")

col_num1, col_num2 = st.columns(2)

with col_num1:
    numero_1 = st.number_input("Digite o primeiro número:", value=0.0, format="%.2f")

with col_num2:
    numero_2 = st.number_input("Digite o segundo número:", value=0.0, format="%.2f")

operacao = st.selectbox(
    "Selecione a operação matemática:",
    ["Adição (+)", "Subtração (-)", "Multiplicação (*)", "Divisão (/)"]
)

if st.button("Calcular"):
    if operacao == "Adição (+)":
        resultado = numero_1 + numero_2
        st.success(f"Resultado da adição: **{resultado:.2f}**")
        
    elif operacao == "Subtração (-)":
        resultado = numero_1 - numero_2
        st.success(f"Resultado da subtração: **{resultado:.2f}**")
        
    elif operacao == "Multiplicação (*)":
        resultado = numero_1 * numero_2
        st.success(f"Resultado da multiplicação: **{resultado:.2f}**")
        
    elif operacao == "Divisão (/)":
        if numero_2 == 0:
            st.error("Erro: Não é possível dividir um número por zero!")
        else:
            resultado = numero_1 / numero_2
            st.success(f"Resultado da divisão: **{resultado:.2f}**")