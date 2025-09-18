# Este é um código de exemplo para nosso agente de IA analisar.
# Ele contém alguns problemas de estilo e um erro simples.

import sys

def  minha_funcao(  parametro1, parametro2):
    '''Uma função com formatação ruim.'''
    resultado = parametro1+parametro2
    
    # Variável não utilizada
    variavel_inutil = "nao faco nada"
    
    print("O resultado é: " + str(resultado))
    
    return resultado

# Chamando a função
minha_funcao( 5,10 )

# Uma variável global que não segue as convenções de nomenclatura (deveria ser TUDO_MAIUSCULO)
minha_Variavel_Global = 100
