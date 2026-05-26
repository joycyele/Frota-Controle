import streamlit as st
import pandas as pd
from datetime import datetime
import urllib.parse

st.set_page_config(page_title="Gestão de Viagens", page_icon="🚛")

st.title("🚛 Diário de Bordo Pro")
st.subheader("Controle de Viagem, Abastecimento e Custos")

with st.form("form_completo", clear_on_submit=False):
    col1, col2 = st.columns(2)
    
    with col1:
        st.info("📍 Rota e KM")
        data = st.date_input("Data", datetime.now())
        origem = st.text_input("Local de Carga (Origem)")
        destino = st.text_input("Local de Descarga (Destino)") # Adicionado campo faltante
        km_inicial = st.number_input("KM Inicial", min_value=0)
        km_final = st.number_input("KM Final", min_value=0)
        
    with col2:
        st.info("💰 Financeiro e Diesel")
        valor_frete = st.number_input("Valor do Frete (R$)", min_value=0.0, step=50.0)
        litros = st.number_input("Litros Diesel", min_value=0.0, step=1.0)
        valor_diesel = st.number_input("Total Diesel (R$)", min_value=0.0, step=10.0)

    st.divider()
    st.info("🔧 Outras Despesas de Estrada")
    c3, c4, c5 = st.columns(3)
    pedagio = c3.number_input("Pedágio (R$)", min_value=0.0)
    borracharia = c4.number_input("Borracharia (R$)", min_value=0.0)
    manutencao = c5.number_input("Manutenção (R$)", min_value=0.0)
    
    obs = st.text_area("Observações Gerais")
    
    submit = st.form_submit_button("Finalizar e Gerar Resumo")

if submit:
    # Lógica de Cálculos
    distancia = km_final - km_inicial
    total_gastos = valor_diesel + pedagio + borracharia + manutencao
    lucro_liquido = valor_frete - total_gastos
    media = distancia / litros if litros > 0 else 0
    
    if km_final < km_inicial:
        st.error("Erro: O KM Final não pode ser menor que o KM Inicial.")
    else:
        st.success("✅ Viagem Calculada!")
        
        # Exibição de Resultados
        res1, res2, res3 = st.columns(3)
        res1.metric("Distância", f"{distancia} km")
        res2.metric("Média", f"{media:.2f} km/l")
        res3.metric("Lucro Líquido", f"R$ {lucro_liquido:.2f}", delta=f"Gasto: R${total_gastos:.2f}", delta_color="inverse")

        # Preparação do texto para WhatsApp
        texto_whatsapp = (
            f"RESUMO DE VIAGEM\n"
            f"📅 Data: {data.strftime('%d/%m/%Y')}\n"
            f"📍 Rota: {origem} x {destino}\n"
            f"🛣️ KM Rodado: {distancia}km\n"
            f"⛽ Média: {media:.2f}km/l\n"
            f"--- DESPESAS ---\n"
            f"⛽ Diesel: R${valor_diesel:.2f}\n"
            f"🛣️ Pedágio: R${pedagio:.2f}\n"
            f"🔧 Outros: R${(borracharia + manutencao):.2f}\n"
            f"--- FINAL ---\n"
            f"💰 Lucro Líquido: R${lucro_liquido:.2f}"
        )
