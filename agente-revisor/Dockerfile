# 1. A IMAGEM BASE: Nosso ponto de partida.
# Usaremos uma imagem oficial do Python na versão 3.10.
# É como escolher o "chassi" do nosso carro.
FROM python:3.10-slim

# 2. O DIRETÓRIO DE TRABALHO: A pasta dentro do contêiner.
# Todos os nossos comandos a partir de agora acontecerão dentro da pasta /app.
WORKDIR /app

# 3. COPIAR OS ARQUIVOS: Mover o código para dentro do contêiner.
# Por enquanto, não temos arquivos para copiar, mas a linha já fica aqui.
# O primeiro "." significa "tudo da pasta atual do projeto".
# O segundo "." significa "para a pasta de trabalho atual" (/app).
COPY . .

# 4. INSTALAR DEPENDÊNCIAS: Instalar as ferramentas do agente.
# Nosso primeiro agente precisa da ferramenta 'pylint' para analisar código Python.
# O comando 'pip install' é o instalador de pacotes do Python.
RUN pip install pylint

# 5. O COMANDO PADRÃO: O que o agente faz quando é ativado.
# Aqui definimos a tarefa padrão do nosso contêiner.
# Ele vai executar o 'pylint' em um arquivo chamado 'codigo_para_analisar.py'.
# O 'CMD' pode ser substituído quando rodamos o contêiner, o que o torna flexível.
CMD ["pylint", "codigo_para_analisar.py"]
