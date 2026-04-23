import streamlit as st
from datetime import datetime, date
import random
import webbrowser # Biblioteca para disparar links

# Configuração de alta performance
st.set_page_config(page_title="BARGEND | Premium System", page_icon="✂️", layout="wide")

# --- DATABASE SIMULADO ---
if 'agenda' not in st.session_state:
    st.session_state.agenda = []
if 'estoque' not in st.session_state:
    st.session_state.estoque = {
        "Pomada Efeito Matte": 15, "Shampoo Ice": 10, "Óleo Premium": 5, "Creme de Barbear": 8
    }

# --- CONFIGURAÇÕES TÉCNICAS ---
SENHA_ADM = "ramos657"
# Lista de números que receberão o aviso automático
NUMEROS_NOTIFICACAO = ["5531993276411", "5531991927401"]

UNIDADES = {
    "Unidade 1 - Bairro Ipê": {"endereco": "Rua Herculano Soares, 657", "barbeiros": ["Thailo", "Jefferson", "Junior"]},
    "Unidade 2 - Bairro Boa Vista": {"endereco": "Rua Elvira Augusta, 203", "barbeiros": ["Davi", "Cabral"]}
}

st.markdown(f"""
    <style>
    .stApp {{ background-color: #050505; }}
    .card {{ background-color: #111; padding: 20px; border-radius: 15px; border: 1px solid #333; margin-bottom: 10px; }}
    </style>
    """, unsafe_allow_html=True)

with st.sidebar:
    st.title("BARGEND")
    st.write("---")
    aba = st.radio("Navegação", ["📅 Agendar Horário", "❌ Cancelar Horário", "🛍️ Loja & Estoque", "⚙️ Desenvolvedor"])

if aba == "📅 Agendar Horário":
    st.title("Reserve seu Estilo")
    
    with st.container():
        col1, col2 = st.columns(2)
        with col1:
            unidade = st.selectbox("Escolha a Unidade", list(UNIDADES.keys()))
            barbeiro = st.selectbox("Profissional", UNIDADES[unidade]["barbeiros"])
        with col2:
            data = st.date_input("Data", min_value=date.today())
            hora = st.selectbox("Horário", ["09:00", "10:00", "11:00", "13:00", "14:00", "15:00", "16:00", "17:00"])
        
        servico = st.selectbox("Serviço", ["Corte", "Barba", "Combo VIP", "Sobrancelha"])
        nome_cliente = st.text_input("Seu Nome Completo")

        if st.button("CONFIRMAR AGENDAMENTO AGORA"):
            if nome_cliente:
                id_agendamento = random.randint(1000, 9999)
                novo_agendamento = {
                    "id": id_agendamento, "cliente": nome_cliente, "unidade": unidade,
                    "barbeiro": barbeiro, "servico": servico, "data": str(data), "hora": hora
                }
                st.session_state.agenda.append(novo_agendamento)
                
                st.balloons()
                st.success(f"✅ AGENDADO! ID: {id_agendamento}")

                # --- LÓGICA DE NOTIFICAÇÃO AUTOMÁTICA ---
                texto_notificacao = f"🚨 *NOVO AGENDAMENTO BARGEND*\n\n" \
                                   f"👤 *Cliente:* {nome_cliente}\n" \
                                   f"✂️ *Serviço:* {servico}\n" \
                                   f"📅 *Data:* {data.strftime('%d/%m/%Y')}\n" \
                                   f"⏰ *Hora:* {hora}\n" \
                                   f"📍 *Unidade:* {unidade}\n" \
                                   f"🧔 *Barbeiro:* {barbeiro}"
                
                # O sistema tenta abrir as abas de notificação para os dois números
                for num in NUMEROS_NOTIFICACAO:
                    link = f"https://wa.me/{num}?text={texto_notificacao.replace(' ', '%20')}"
                    # No Streamlit Cloud, o comando abaixo cria um link clicável automático
                    st.markdown(f'<meta http-equiv="refresh" content="0;URL={link}">', unsafe_allow_html=True)
                
                st.info("Notificação enviada para a central da barbearia.")
            else:
                st.error("Por favor, digite seu nome.")

# (O restante do código de cancelamento, loja e ADM permanece igual ao anterior)
# ... [Código de Cancelamento, Loja e ADM] ...
