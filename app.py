import streamlit as st


st.title("Meu blog pessoal! :3")
st.write("Bem-vindxs ao meu blog pessoal!")

st.header("Sobre mim")
st.write("Olá! Meu nome é Ariel! Tenho 18 anos e sou estudante de informática.")
st.write("Gosto de jogar videogame, ouvir música e passar tempo com o meu namorado.")

st.header("Meus Hobbies")
st.write("Ouvir música")
st.write("Conversar com meu namorado")
st.write("Jogar videogame")

st.header("Imagem do meu personagem favorito do anime Tokyo Revengers:")
st.image("baji.png", width=250)

st.header("Interatividade")
nome = st.text_input("Qual é o seu nome?")

if nome:
    st.write("Olá,", nome, "! Seja bem-vindx!")

st.header("Verificação de idade")
idade = st.number_input(
    "Digite sua idade:",
    min_value=0,
    max_value=120,
    step=1
)

if st.button("Verificar idade"):
    if idade >= 18:
        st.success("Você é maior de idade!")
    else:
        st.warning("Você é menor de idade!")

st.header("Entre em contato")
mensagem = st.text_area("Digite sua mensagem:")

if st.button("Enviar mensagem"):
    if mensagem:
        st.success("Mensagem registrada na página!")
        st.write("Mensagem:", mensagem)
    else:
        st.warning("Digite uma mensagem antes de enviar.")

