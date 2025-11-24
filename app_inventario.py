import os
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Produtos", layout="centered")

st.title("📦 Consulta de Produtos")
st.markdown("#### Desenvolvido por Rafael Salvador")
st.write("Selecione um produto para ver o código de barras.")

# 🔧 AJUSTE AQUI os nomes das colunas da SUA planilha
COL_NOME = "Descricao"
COL_CODIGO = "Código de Barras"

# 🔧 AJUSTE AQUI a pasta e a extensão das imagens
PASTA_IMAGENS = "imagens"
EXTENSAO_IMAGEM = ".png"

@st.cache_data
def carregar_dados():
    df = pd.read_excel("tabela_itens.xlsx")
    return df

df = carregar_dados()

nomes_produtos = df[COL_NOME].tolist()

produto_escolhido = st.selectbox(
    "Produto:",
    options=nomes_produtos,
    index=None,
    placeholder="Escolha..."
)

if produto_escolhido:
    produto = df[df[COL_NOME] == produto_escolhido].iloc[0]

    codigo = str(produto[COL_CODIGO])

    # monta o caminho da imagem a partir do código de barras
    caminho_imagem = os.path.join(PASTA_IMAGENS, codigo + EXTENSAO_IMAGEM)

    st.markdown("---")
    st.subheader("Dados do produto")
    st.write(f"**Descrição:** {produto_escolhido}")
    st.write(f"**Código de barras:** `{codigo}`")

    st.markdown("### Código de barras")

    if not os.path.exists(caminho_imagem):
        st.error(f"Imagem não encontrada em: `{caminho_imagem}`")
    else:
        st.image(caminho_imagem, use_container_width=True)

