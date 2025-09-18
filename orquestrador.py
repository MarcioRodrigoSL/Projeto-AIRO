import subprocess
import os
import shlex

def executar_agente(nome_agente, argumentos):
    """
    Função para construir e executar um agente Docker.
    """
    print(f"\n--- Acionando o {nome_agente} ---")
    
    # Constrói o caminho completo para a pasta do agente
    caminho_agente = os.path.join(os.getcwd(), nome_agente)
    
    # 1. Constrói a imagem do agente.
    # Usamos capture_output=True para não poluir a tela com a saída do build.
    print("Construindo imagem do agente (pode usar cache)...")
    subprocess.run(
        ["docker", "build", "-t", nome_agente, "."],
        cwd=caminho_agente,  # Executa o comando na pasta do agente
        capture_output=True, 
        text=True
    )
    
    # 2. Executa o contêiner do agente com os argumentos da tarefa.
    print(f"Executando tarefa com os argumentos: {argumentos}")
    comando_run = ["docker", "run", "--rm", nome_agente] + argumentos
    
    resultado = subprocess.run(
        comando_run,
        capture_output=True,
        text=True,
        encoding='utf-8' # Garante a codificação correta da saída
    )
    
    print("--- Tarefa concluída ---")
    # Retorna a saída padrão (stdout) do contêiner para quem chamou a função.
    return resultado.stdout

def analisar_e_executar_tarefa(tarefa_em_texto):
    """
    Analisa a tarefa, decide qual agente chamar, executa e RETORNA o resultado.
    Esta é a "inteligência" do nosso orquestrador.
    """
    print(f"\n>>> Analisando nova tarefa: '{tarefa_em_texto}'")
    
    # Converte o texto para minúsculas para facilitar a análise
    tarefa_lower = tarefa_em_texto.lower()
    
    # Divide a string em uma lista de palavras de forma segura
    palavras = shlex.split(tarefa_lower)

    # Lógica para decidir qual agente usar
    if "pesquisar" in tarefa_lower and len(palavras) > 1:
        # Tarefa de pesquisa
        agente_alvo = "agente-pesquisador"
        tema = palavras[-1].replace("_", " ").capitalize().replace(" ", "_")
        tarefa_argumentos = ["sh", "pesquisar.sh", tema]
        
        resultado = executar_agente(agente_alvo, tarefa_argumentos)
        return resultado

    elif "analisar" in tarefa_lower and len(palavras) > 1:
        # Tarefa de revisão de código
        agente_alvo = "agente-revisor"
        arquivo = palavras[-1]
        tarefa_argumentos = ["pylint", arquivo]
        
        resultado = executar_agente(agente_alvo, tarefa_argumentos)
        return resultado
        
    else:
        # Se não entender a tarefa
        mensagem_erro = "[ERRO] Não entendi a tarefa. Por favor, use 'pesquisar <tema>' ou 'analisar <arquivo.py>'."
        print(mensagem_erro)
        return mensagem_erro

def iniciar_modo_terminal():
    """Inicia o loop interativo para receber tarefas no terminal."""
    print("="*40)
    print("  BEM-VINDO AO ORQUESTRADOR DO PROJETO AIRO (MODO TERMINAL)")
    print("="*40)
    print("Digite sua tarefa ou 'sair' para terminar.")
    
    while True:
        tarefa_usuario = input("\nSua tarefa: ")
        
        if tarefa_usuario.lower() == 'sair':
            print("Finalizando o Orquestrador AIRO. Até logo!")
            break
        
        # Chama a função de análise e imprime o resultado no terminal
        resultado_final = analisar_e_executar_tarefa(tarefa_usuario)
        print("\n--- Resultado da Tarefa ---")
        print(resultado_final)

# Este bloco só será executado se rodarmos 'python orquestrador.py' diretamente.
# Se o arquivo for importado pelo 'interface.py', este bloco será ignorado.
if __name__ == "__main__":
    iniciar_modo_terminal()



