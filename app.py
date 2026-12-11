
import streamlit as st

# Essa parte serve para configurar a página do portfólio. 
# Nela definimos o título que aparece na aba do navegador, o ícone e o formato da página, 
# deixando o conteúdo mais organizado e aproveitando melhor o espaço da tela.
st.set_page_config(
    page_title="Meu Portfólio",
    page_icon="tiimg.png",
    layout="wide"
)

st.title("Meu Portfólio Pessoal")
st.subheader("Bem-vindo ao meu portfólio!")

st.header("Sobre mim")

st.write("""
Olá! Meu nome é Ariel e sou estudante do curso Técnico em Informática.
Gosto bastante de tecnologia e de aprender coisas novas.
Tenho interesse em engenharia de software e desenvolvimento de sites.
Estou sempre buscando melhorar meus conhecimentos na área da informática.
Meu objetivo é me tornar um profissional qualificado e trabalhar com tecnologia.
""")

st.image(
    "ti.png",
    caption="Tecnologia e informática",
    width=300
)

st.divider()

st.header("Minha formação")

st.write("**Curso:** Técnico em Informática")
st.write("**Instituição:** Instituto Federal de Mato Grosso do Sul Campus Ponta Porã.")
st.write("**Semestre:** 6º semestre")

st.subheader("Minhas disciplinas favoritas")

st.markdown("""
- Automação
- Programação
- Redes de Computadores
""")

st.divider()

st.header("Minhas habilidades")

st.subheader("Conhecimentos")

st.markdown("""
- Python
- Java script
- HTML e CSS
""")

st.subheader("Meus hobbies")

st.markdown("""
- Jogar videogame
- Ouvir música
- Assistir animes
""")

st.subheader("Área em que gostaria de trabalhar")

st.write("""
Gostaria de trabalhar com desenvolvimento de software,
criando programas, sites e aplicativos.
Tenho interesse em aprender novas linguagens de programação
e desenvolver projetos na área de tecnologia.
""")

st.divider()

st.header("Conheça o visitante")

# Essa parte cria campos para o visitante informar seu nome e sua idade. 
# O st.text_input() recebe textos, enquanto o st.number_input() permite digitar números. 
# Essas informações são utilizadas para apresentar os dados do visitante.
nome = st.text_input("Digite seu nome:")

idade = st.number_input(
    "Digite sua idade:",
    min_value=0,
    max_value=120,
    step=1
)

curso_interesse = st.selectbox(
    "Qual curso você tem interesse?",
    [
        "Técnico em Informática",
        "Desenvolvimento de Sistemas",
        "Redes de Computadores",
        "Outro"
    ]
)

mensagem = st.text_area("Deixe uma mensagem:")

if st.button("Exibir informações"):

    if nome.strip() != "":
        st.subheader("Informações do visitante")

        st.write("Nome:", nome)
        st.write("Idade:", idade, "anos")
        st.write("Curso escolhido:", curso_interesse)
        st.write("Mensagem:", mensagem)

        if idade >= 18:
            st.success("Você é maior de idade!")
        else:
            st.warning("Você é menor de idade!")

    else:
        st.error("Por favor, digite seu nome.")

st.divider()

st.header("Calculadora")

numero1 = st.number_input(
    "Digite o primeiro número:",
    value=0.0,
    key="num1"
)

numero2 = st.number_input(
    "Digite o segundo número:",
    value=0.0,
    key="num2"
)

operacao = st.selectbox(
    "Escolha uma operação:",
    [
        "Adição",
        "Subtração",
        "Multiplicação",
        "Divisão"
    ]
)

if st.button("Calcular"):

    if operacao == "Adição":
        resultado = numero1 + numero2
        st.success(f"Resultado: {resultado}")

    elif operacao == "Subtração":
        resultado = numero1 - numero2
        st.success(f"Resultado: {resultado}")

    elif operacao == "Multiplicação":
        resultado = numero1 * numero2
        st.success(f"Resultado: {resultado}")

# Essa parte realiza a divisão entre dois números. 
# Antes de calcular, o programa verifica se o segundo número é diferente de zero. 
# Caso seja zero, aparece uma mensagem de erro, evitando que o programa tente realizar uma divisão inválida.
    elif operacao == "Divisão":

        if numero2 != 0:
            resultado = numero1 / numero2
            st.success(f"Resultado: {resultado}")
        else:
            st.error("Erro! Não é possível dividir por zero.")

st.divider()

st.caption("Meu Portfólio Pessoal - Desenvolvido com Python e Streamlit")
