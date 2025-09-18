#!/bin/sh
# Script que aceita um tema de pesquisa como argumento.

# Pega o primeiro argumento passado para o script e o armazena na variável TEMA.
# Se nenhum argumento for passado, usa "Inteligência_artificial" como padrão.
TEMA=${1:-"Inteligência_artificial"}

echo "Pesquisando na Wikipedia sobre o tema: $TEMA"

# Usa a variável TEMA para construir a URL dinamicamente.
curl -s "https://pt.wikipedia.org/w/api.php?action=query&prop=extracts&exintro&explaintext&format=json&titles=$TEMA" | jq

