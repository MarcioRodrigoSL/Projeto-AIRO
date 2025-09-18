# 🤖 Projeto AIRO: Sua Equipe de Agentes de IA

**AIRO (Artificial Intelligence Robotic Orchestrator)** é uma plataforma de automação de tarefas de TI que simula uma equipe de agentes de IA especialistas. O sistema é controlado por uma interface web simples, onde um agente orquestrador central analisa os pedidos do usuário e delega as tarefas para o agente especialista apropriado, que executa a tarefa em um ambiente seguro e isolado.

Este projeto foi desenvolvido como um portfólio para demonstrar habilidades em arquitetura de software, conteinerização com Docker, automação de processos e desenvolvimento full-stack em Python.

---

## 🏛️ Arquitetura do Sistema

O Projeto AIRO é baseado em uma arquitetura de microsserviços, onde cada componente tem uma responsabilidade clara:

*   **Interface Web (Frontend):** Construída com **Streamlit**, fornece uma interface de usuário amigável para que o usuário possa submeter tarefas em linguagem natural.
*   **Agente Orquestrador (Backend/Cérebro):** Um script Python que atua como o cérebro do sistema. Ele analisa a solicitação do usuário, decide qual especialista é necessário e aciona o agente correspondente.
*   **Agentes Especialistas (Workers/Músculos):** Contêineres **Docker** independentes, cada um com uma habilidade específica. Atualmente, a equipe é composta por:
    *   **`agente-revisor`**: Especialista em análise de qualidade de código Python, utilizando a ferramenta `pylint`.
    *   **`agente-pesquisador`**: Especialista em buscar informações na internet, utilizando `curl` para acessar APIs externas.

![Diagrama de Arquitetura do AIRO](./assets/diagrama-airo.png)

---

## 🚀 Tecnologias Utilizadas

*   **Linguagem Principal:** Python 3
*   **Conteinerização e Isolação:** Docker
*   **Interface Web:** Streamlit
*   **Automação de Shell:** Shell Script (`.sh`)
*   **Ferramentas dos Agentes:** `pylint`, `curl`, `jq`

---

## ⚙️ Como Executar o Projeto

Para executar o Projeto AIRO em sua máquina local, siga os passos abaixo.

**Pré-requisitos:**
*   [Docker Desktop](https://www.docker.com/products/docker-desktop/ ) instalado e em execução.
*   [Python 3](https://www.python.org/downloads/ ) instalado.

**Passos:**

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/SEU_USUARIO/Projeto-AIRO.git
    cd Projeto-AIRO
    ```

2.  **Instale as dependências Python:**
    ```bash
    pip install streamlit
    ```

3.  **Inicie a interface do AIRO:**
    ```bash
    streamlit run interface.py
    ```

4.  **Acesse a interface:** Abra seu navegador e acesse a `Local URL` fornecida pelo Streamlit (geralmente `http://localhost:8501` ).

5.  **Exemplos de Tarefas para Testar:**
    *   `pesquisar Blockchain`
    *   `analisar codigo_para_analisar.py`
    *   `pesquisar Python`

---

## 🧠 Desafios e Aprendizados

O desenvolvimento do AIRO foi uma jornada de aprendizado prático em várias áreas críticas da engenharia de software:

*   **Depuração de Rede em Contêineres:** Um dos maiores desafios foi diagnosticar problemas de conectividade do `agente-pesquisador`. Isso levou a uma depuração profunda que envolveu o cache do Docker (`--no-cache`), formatação de scripts de shell (LF vs. CRLF) e o tratamento de caracteres especiais entre o PowerShell do Windows e o shell do Linux.
*   **Arquitetura Modular:** Projetar o sistema de forma que novos agentes possam ser adicionados facilmente sem modificar o núcleo do orquestrador.
*   **Comunicação Inter-Processos:** Implementar a comunicação entre o script Python principal (orquestrador) e os processos efêmeros dos contêineres Docker, capturando suas saídas de forma eficaz.

---

*Este projeto foi desenvolvido por Márcio Rodrigo S. Lima.*

