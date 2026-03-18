# ===================== TRATAMENTO DE EXCEÇÕES =====================

#1. Faça um programa que solicite à pessoa usuária digitar dois números float e calcular a divisão entre esses números. O código deve conter um tratamento de 
#erro, indicando o tipo de erro que foi gerado caso a divisão não seja possível de realizar.

#Teste o programa com o segundo valor numérico do input igual a 0. Também teste utilizando caracteres textuais no input para checar os tipos de erro que ocorrem.



try:
    number1 = float(input ('Digite um numero: '))
    number2 = float(input ('Digite outro numero: '))
    conta = round(number1/number2, 2)
    print(conta)
except ValueError: 
    print("Erro de valor")

except TypeError:
    print("Erro de tipo")

except ZeroDivisionError:
    print("Erro de divisao por zero")

except Exception as e:
    print (f"Falha no processamento: {e}") 
else:
    print("Tudo funcionou bem")

finally:
    print("Vamos encerrar por aqui")    


vendas_filiais = {'SP': 95, 'ES': 64, 'MG': 52, 'RJ': -22}

try:
    estadu = input("Digite o estado da consulta: ").upper()
    consulta = vendas_filiais[estadu]
    if consulta < 0:
        raise ValueError("Vendas negativas detectadas!")
    
    print(f"O estado {estadu} tem {consulta} vendas")

except TypeError:
    print('Erro de tipo!')

except KeyError:
    print("Esse estado nao esta no nosso banco de dados!")

except ValueError as e:
    print(f"Erro de Integridade: {e}")

else:
    print("Tudo certo, amigo!")

finally:
    print("Consulta encerrada")



# ===================== LOOPS / ESTRUTURAS DE REPETIÇÃO =====================

#3. Crie uma função que recebe uma lista como parâmetro e converta todos os valores da lista para float. A função deve conter 
#um tratamento de erro indicando o tipo de erro gerado e retornar a lista caso não tenha ocorrido nenhum erro. Por fim, deve 
#ter a cláusula finally para imprimir o texto: 'Fim da execução da função'.


lista_de_qualquer_coisa = [12, 2, 3, 44, 'p', 23.2]

def func_lista(lista):

    try:
        lista2 = [float(n) for n in lista]
        print(lista2)
    except ValueError:
        print("Erro de valor")
    else:
        print("Tudo certo")
    finally:
        print("Fim do programa") 
    
   


func_lista(lista_de_qualquer_coisa)





# ===================== CONDICIONAIS =====================



filiais = ["SP", "RJ", "MG", "PE"]

try:
    posicao = filiais[int(input("Digite a posicao da filial no sistema: "))]

except ValueError:
    print("Erro de valor")

except IndexError: 
    print("Posição não existe no sistema")

else:
    print(posicao)
    print ("Rodou tudo bem")

finally:
    print("Fim do programa!")



# ===================== LOOPS / ESTRUTURAS DE REPETIÇÃO =====================

#4. Crie uma função que recebe duas listas como parâmetros e agrupe os elementos um a um das listas, formando uma lista de tuplas 
#de 3 elementos, no qual o primeiro e segundo elemento da tupla são os valores na posição i das listas e o terceiro elemento é a 
#soma dos valores na posição i das listas.


#A função deve conter um tratamento de erro indicando o tipo de erro gerado e retornar como resultado a lista de tuplas. Caso as listas 
#enviadas como parâmetro tenham tamanhos diferentes, a função deve retornar um IndexError com a frase: 'A quantidade de elementos em cada'
#' lista é diferente.' Dados para testar a função:

lista1 = [4,6,7,9,'A']
lista2 = [-4,'E',8,7,9]

def geradordetuplas (ls1, ls2):
    resultado = None
    try:
        if len(ls1) != len(ls2):
            raise IndexError ("As quantidades de elementos nas listas são diferentes!")

        resultado = [(n, m, n+m) for n, m in zip(ls1, ls2)]

        
    except IndexError as e:
        print("Erro:",e)

    except TypeError:
        print("Erro de tipo. Não da pra somar tipos de dados diferentes")
    
    
    return resultado

geradordetuplas(lista1, lista2)





#Desenvolver um sistema simples para processar vendas em um estoque. O programa deve receber o nome de um produto 
# e a quantidade desejada, realizando as seguintes verificações:

#Existência: Checar se o produto solicitado está cadastrado no dicionário de estoque.

#Disponibilidade: Verificar se a quantidade em estoque é suficiente para atender à venda.

#Atualização: Caso a venda seja possível, subtrair a quantidade vendida do estoque total e exibir o saldo atualizado.

#Tratamento de Erros: Exibir mensagens específicas caso o produto não seja encontrado ou o estoque seja insuficiente.

estoque_tecnologia = {
    "Monitor": 10,
    "Teclado": 5,
    "Mouse": 20,
    "Headset": 8
}

def vender_produto (produto: str, quantidade: int):
    try:
        estoque_atual = estoque_tecnologia[produto]

        if quantidade <= 0:
            raise ValueError ("Valor inexistente"
                              )
        if estoque_atual <= 0:
            raise ValueError ("Valor incompatível")
    
        if quantidade > estoque_atual:
            raise ValueError ("Quantidade insuficiente no nosso estoque")
        
        estoque_tecnologia[produto] -= quantidade

    except KeyError:
        print("Produto indisponivel no nosso estoque")
    
    except ValueError as e:
        print(f"Erro na consulta: {e}")

    finally:
        print("Fim da venda")

    return estoque_tecnologia    



    
vender_produto ("Monitor", -12)




# ===================== LOOPS / ESTRUTURAS DE REPETIÇÃO =====================

lista1 = [4, 6, 7, 9, 10]
lista2 = [-4, 6, 8] # Listas de tamanhos diferentes para testar o erro

def geradordetuplas(ls1, ls2):
    # 1. Criamos o "balde" vazio
    resultado = None 

    try:
        if len(ls1) != len(ls2):
            raise IndexError("A quantidade de elementos em cada lista é diferente.")
        
        # 2. Se tudo der certo, preenchemos o balde
        resultado = [(n, m, n + m) for n, m in zip(ls1, ls2)]
        print("✅ Processamento concluído com sucesso.")

    except IndexError as e:
        print(f" Erro detectado: {e}")
    
    finally:
        print(" Fim da execução da função.")

    # 3. O return fica aqui fora, solitário e elegante
    return resultado

# Testando
minha_lista = geradordetuplas(lista1, lista2)
print(f"O que a função devolveu: {minha_lista}")


#5. Como desafio, você recebeu a tarefa de desenvolver um código que contabiliza as pontuações de estudantes de uma instituição 
#de ensino de acordo com suas respostas num teste. Este código deve ser testado para um exemplo de 3 estudantes com uma lista de
#listas em que cada lista possui as respostas de 5 questões objetivas de cada estudante. Cada questão vale um ponto e as alternativas
#possíveis são A, B, C ou D.

#Caso alguma alternativa em um dos testes não esteja entre as alternativas possíveis, você deve lançar um ValueError com a mensagem 
#"A alternativa [alternativa] não é uma opção de alternativa válida". O cálculo das 3 notas só será realizado mediante as entradas 
#com as alternativas A, B, C ou D em todos os testes. Se não for lançada a exceção, será exibida uma lista com as notas em cada teste.

#Os dados para o teste do código são:

#Gabarito das provas:

gabarito = ['D', 'A', 'B', 'C', 'A']

#notas sem excecao:

testes_sem_ex = [['D', 'A', 'B', 'C', 'A'], ['C', 'A', 'A', 'C', 'A'], ['D', 'B', 'A', 'C', 'A']]

#notas com excecao:

testes_com_ex = [['D', 'A', 'B', 'C', 'A'], ['C', 'A', 'A', 'E', 'A'], ['D', 'B', 'A', 'C', 'A']]


    


gabarito = ['D', 'A', 'B', 'C', 'A']

def corretor_provas(lista_testes):
    notas_finais = []
    try:
        for respostas in lista_testes:
            nota_estudante = 0
            for i in range(len(respostas)):
                # 1. Validação: A alternativa é permitida?
                if respostas[i] not in ['A', 'B', 'C', 'D']:
                    raise ValueError(f"A alternativa {respostas[i]} não é uma opção de alternativa válida")
                
                # 2. Contabilização: Resposta igual ao gabarito?
                if respostas[i] == gabarito[i]:
                    nota_estudante += 1
            
            notas_finais.append(nota_estudante)

    except ValueError as e:
        print(f"❌ Erro detectado: {e}")
        return None # Se deu erro em um, invalida tudo como pediu o exercício
    
    else:
        # Só executa se TODAS as alternativas de TODOS os alunos estiverem corretas
        print("✅ Cálculo realizado com sucesso!")
        return notas_finais
    
    finally:
        print("Fim do processamento dos testes.")

# --- TESTES ---

print("--- Testando COM exceção ---")
resultado_erro = corretor_provas([['D', 'A', 'B', 'C', 'A'], ['C', 'A', 'A', 'E', 'A'], ['D', 'B', 'A', 'C', 'A']])
print(f"Notas: {resultado_erro}")

print("\n--- Testando SEM exceção ---")
resultado_sucesso = corretor_provas([['D', 'A', 'B', 'C', 'A'], ['C', 'A', 'A', 'C', 'A'], ['D', 'B', 'A', 'C', 'A']])
print(f"Notas: {resultado_sucesso}")


#6. Você está trabalhando com processamento de linguagem natural (NLP) e, dessa vez, sua líder requisitou que você criasse um 
#trecho de código que recebe uma lista com as palavras separadas de uma frase gerada pelo ChatGPT.

#Você precisa criar uma função que avalia cada palavra desse texto e verificar se o tratamento para retirar os símbolos de 
#pontuação (',' '.', '!' e '?') foi realizado. Caso contrário, será lançada uma exceção do tipo ValueError apontando o 1º 
#caso em que foi detectado o uso de uma pontuação por meio da frase "O texto apresenta pontuações na palavra "[palavra]".". 
#Essa demanda é voltada para a análise do padrão de frases geradas pela inteligência artificial.

#Lista tratada: 

lista_tratada = ['Python', 'é', 'uma', 'linguagem', 'de', 'programação', 'poderosa', 'versátil',
                  'e', 'fácil', 'de', 'aprender', 'utilizada', 'em', 'diversos', 'campos', 'desde',
                  'análise', 'de', 'dados', 'até', 'inteligência', 'artificial']

#lista nao tratada: 

lista_nao_tratada = ['Python', 'é', 'uma', 'linguagem', 'de', 'programação', 'poderosa', 'versátil',
                  'e', 'fácil,', 'de', 'aprender', 'utilizada', 'em', 'diversos', 'campos,', 'desde',
                  'análise', 'de', 'dados', 'até', 'inteligência', 'artificial!']


def verificador_de_tratamento (lista_de_palavras):
    pontuacoes = [",",'!',"?",'.']
    
    try:
        for palavra in lista_de_palavras:
            for letra in palavra:
                    if letra in pontuacoes:
                         raise ValueError (f"Texto apresenta erro de pontuacao na palavra: {palavra}")
    except ValueError as e:
         print(f"Erro: {e}")

    finally:
         print("Programa finalizado!")


verificador_de_tratamento(lista_nao_tratada)



#7. Você foi contratado(a) como uma pessoa cientista de dados para auxiliar um laboratório que faz experimentos sobre 
#o comportamento de uma cultura de fungos. O laboratório precisa avaliar constantemente a razão (divisão) entre os dados 
#de pressão e temperatura do ambiente controlado recolhidos durante a experimentação para definir a melhor condição para 
#os testes.

#Para cumprir com a demanda, você precisa criar uma função divide_colunas que recebe os dados das colunas de pressão e 
#temperatura (que vem no formato de listas) e gerar uma nova coluna com o resultado da divisão. Os parâmetros da função 
#são as duas listas e você deve tratar dentro dela ao menos 2 tipos de exceções:

#Verificar se as listas têm o mesmo tamanho (ValueError)
#Verificar se existe alguma divisão por zero (ZeroDivisionError)
#Para testar a função, vamos realizar a divisão entre duas listas de dados coletados no experimento, com os valores de 
#pressão e temperatura do ambiente controlado.

#Como teste, use os seguintes dados:

pressoes = [100, 120, 140, 160, 180]
temperaturas = [20, 25, 30, 35, 40]

#Dados com exceção:

#1) Exceção de ZeroDivisionError

pressoes1 = [60, 120, 140, 160, 180]
temperaturas1 = [0, 25, 30, 35, 40]

#2) Exceção de ValueError

pressoes2 = [100, 120, 140, 160]
temperaturas2 = [20, 25, 30, 35, 40]

def divide_colunas (coluna1, coluna2):

    try:
        nova_coluna = [round(a/b, 2) for a, b in zip(coluna1, coluna2)]
        
        if len(coluna1) != len(coluna2):
            raise ValueError ("Colunas com tamanhos diferentes!")
        
        return nova_coluna   
    
    except ZeroDivisionError:
        print("Erro: Não se divide por zero")

    except ValueError as e:
        print(f"Erro: {e}")

       



divide_colunas(pressoes2, temperaturas2)

