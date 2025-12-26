import streamlit as st

# 1. Configuração e Inicialização
st.set_page_config(page_title="Lista de Compras Pro", page_icon="🛒", layout="wide")

if 'carrinho' not in st.session_state:
    st.session_state.carrinho = []

# FUNÇÕES DE AÇÃO
def marcar_como_finalizado(index):
    st.session_state.carrinho[index]["finalizado"] = True

def desmarcar_item(index):
    st.session_state.carrinho[index]["finalizado"] = False

def limpar_lista():
    st.session_state.carrinho = []

st.title("🛒 Lista de Compras com Preços")

# --- 2. RESUMO FINANCEIRO (Métricas) ---
total_geral = sum(item['qtd'] * item['preco'] for item in st.session_state.carrinho)
total_no_carrinho = sum(item['qtd'] * item['preco'] for item in st.session_state.carrinho if item['finalizado'])

m1, m2, m3 = st.columns(3)
m1.metric("Total Planejado", f"R$ {total_geral:.2f}")
m2.metric("Total no Carrinho", f"R$ {total_no_carrinho:.2f}", delta=f"R$ {total_geral - total_no_carrinho:.2f} faltantes", delta_color="inverse")
m3.metric("Itens na Lista", len(st.session_state.carrinho))

st.divider()

# --- 3. FORMULÁRIO DE ENTRADA ---
with st.form("novo_item", clear_on_submit=True):
    c1, c2, c3 = st.columns([3, 1, 1])
    nome = c1.text_input("O que comprar?")
    qtd = c2.number_input("Qtd:", min_value=1, value=1)
    preco = c3.number_input("Preço Unit. (R$):", min_value=0.0, value=0.0, step=0.50)
    
    if st.form_submit_button("➕ Adicionar à Lista"):
        if nome:
            st.session_state.carrinho.append({
                "nome": nome, 
                "qtd": qtd, 
                "preco": preco, 
                "finalizado": False
            })
            st.rerun()

# --- 4. EXIBIÇÃO EM COLUNAS ---
col_pendente, col_carrinho = st.columns(2)

with col_pendente:
    st.subheader("⏳ Pendentes")
    for i, item in enumerate(st.session_state.carrinho):
        if not item["finalizado"]:
            subtotal = item['qtd'] * item['preco']
            st.checkbox(
                f"{item['nome']} ({item['qtd']}x) - R$ {subtotal:.2f}", 
                key=f"p_{i}_{item['nome']}", 
                on_change=marcar_como_finalizado, 
                args=(i,)
            )

with col_carrinho:
    st.subheader("✅ No Carrinho")
    for i, item in enumerate(st.session_state.carrinho):
        if item["finalizado"]:
            subtotal = item['qtd'] * item['preco']
            st.checkbox(
                f"~~{item['nome']}~~ - R$ {subtotal:.2f}", 
                value=True, 
                key=f"c_{i}_{item['nome']}", 
                on_change=desmarcar_item, 
                args=(i,)
            )

st.divider()
if st.button("🗑️ Limpar Tudo", use_container_width=True, on_click=limpar_lista):
    st.rerun()
