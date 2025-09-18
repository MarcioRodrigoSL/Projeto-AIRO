# PROJETO AIRO - AGENTE PESQUISADOR
# Dockerfile - Versão com a sintaxe do COPY corrigida

# 1. A IMAGEM BASE
# Usaremos uma imagem base do Alpine Linux, que é leve e segura.
FROM alpine:latest

# 2. INSTALAR DEPENDÊNCIAS
# 'curl' para acessar a internet e 'jq' para formatar JSON.
RUN apk add --no-cache curl jq

# 3. DIRETÓRIO DE TRABALHO
# Define a pasta padrão para os comandos dentro do contêiner.
WORKDIR /data

# 4. COPIAR OS ARQUIVOS DO PROJETO
# Esta é a linha crucial, agora com a sintaxe correta (espaço entre os pontos).
# Ela copia todos os arquivos da pasta 'agente-pesquisador' (incluindo o nosso script 'pesquisar.sh')
# para dentro da pasta '/data' no contêiner.
COPY . .

# 5. COMANDO PADRÃO
# Este comando só será executado se não especificarmos outra tarefa.
CMD ["sh", "-c", "curl -s ipinfo.io | jq"]

