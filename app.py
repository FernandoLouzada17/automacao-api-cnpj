import io
import streamlit as st
import api_service as api
import database as db

st.set_page_config(page_title="Consulta CNPJ via API", page_icon="🏢", layout="wide")
db.criar_tabela()

st.title("🏢 Automação de Consulta de CNPJ (API + SQL + Excel)")
st.caption("Consome a BrasilAPI em tempo real, trata o JSON, armazena em SQLite e exporta relatórios.")

# --- BUSCA NA API ---
with st.form("form_cnpj"):
    col1, col2 = st.columns([3, 1])
    cnpj_input = col1.text_input("Digite o CNPJ (com ou sem pontuação)", placeholder="Ex: 00.000.000/0001-91")
    buscar = col2.form_submit_button("🔍 Consultar e Salvar", type="primary", use_container_width=True)

if buscar:
    with st.spinner("Consultando BrasilAPI..."):
        empresa, erro = api.consultar_cnpj(cnpj_input)
        
    if erro:
        st.error(erro)
    else:
        db.salvar_empresa(empresa)
        st.success(f"Empresa **{empresa['razao_social']}** consultada e salva no banco!")
        
        c1, c2, c3 = st.columns(3)
        c1.metric("Situação Cadastral", empresa["situacao"])
        c2.metric("Localização", f"{empresa['municipio']} - {empresa['uf']}")
        c3.metric("Capital Social", f"R$ {empresa['capital_social']:,.2f}")

st.divider()

# --- HISTÓRICO E EXPORTAÇÃO ---
st.subheader("📋 Histórico de Empresas Consultadas (SQLite)")
df = db.listar_empresas()

if df.empty:
    st.info("Nenhuma empresa consultada ainda. Teste com um CNPJ acima (ex: 00000000000191 - Banco do Brasil).")
else:
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    # Botões de Exportação (CSV e Excel)
    col_exp1, col_exp2, col_del = st.columns([1, 1, 2])
    
    csv_bytes = df.to_csv(index=False).encode("utf-8-sig")
    col_exp1.download_button(
        label="⬇️ Baixar Relatório CSV",
        data=csv_bytes,
        file_name="empresas_consultadas.csv",
        mime="text/csv",
        use_container_width=True
    )
    
    buffer = io.BytesIO()
    df.to_excel(buffer, index=False, engine="openpyxl")
    col_exp2.download_button(
        label="📊 Baixar Relatório Excel (.xlsx)",
        data=buffer.getvalue(),
        file_name="empresas_consultadas.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True
    )
    
    with col_del:
        id_del = st.selectbox("Selecionar ID para excluir", df["id"].tolist())
        if st.button("🗑️ Excluir Registro"):
            db.excluir_empresa(id_del)
            st.rerun()