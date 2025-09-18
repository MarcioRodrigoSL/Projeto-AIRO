import streamlit as st
import time

# Importa a função principal do nosso outro arquivo!
from orquestrador import analisar_e_executar_tarefa

# --- Configuração da Página ---
st.set_page_config(page_title="Projeto AIRO", layout="wide")

# --- Interface do Usuário ---
st.title("🤖 Projeto AIRO: Sua Equipe de Agentes de IA")
st.write("Bem-vindo à interface de controle do AIRO. Digite sua tarefa abaixo e clique em 'Executar'.")

# Caixa de texto para o usuário digitar a tarefa
tarefa_usuario = st.text_input("Sua tarefa:", "pesquisar Blockchain")

# Botão para executar a tarefa
if st.button("Executar Tarefa"):
    if tarefa_usuario: # Verifica se o usuário digitou algo
        st.write(f"Tarefa recebida: '{tarefa_usuario}'")
        
        # Mostra uma mensagem de "processando" enquanto o orquestrador trabalha
        with st.spinner("O Orquestrador está analisando e acionando os agentes... Por favor, aguarde."):
            # --- AQUI ACONTECE A MÁGICA ---
            # Chama a função do orquestrador e captura o resultado
            resultado_final = analisar_e_executar_tarefa(tarefa_usuario)
        
        st.success("Tarefa concluída!")
        
        # Exibe o resultado final na tela
        st.subheader("Resultado da Execução:")
        st.code(resultado_final, language=None)
    else:
        st.warning("Por favor, digite uma tarefa antes de executar.")


