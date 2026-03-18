# ===================== ESTRUTURAS DE DADOS =====================

nomes = ["joão", "MaRia", "JOSÉ"]
sobrenomes = ["SILVA", "souza", "Tavares"]


juntamento = list(map(lambda x, y: x.title() + ' ' + y.title(), nomes, sobrenomes ))
juntamento



# ===================== LOOPS / ESTRUTURAS DE REPETIÇÃO =====================

#Escreva uma função chamada calcula_pontos que recebe como parâmetros duas listas de números inteiros, 
#representando os gols marcados e sofridos pelo time em cada partida do campeonato. A função deve retornar 
#a pontuação do time e o aproveitamento em percentual, levando em consideração que a vitória vale 3 pontos, 
#o empate vale 1 ponto e a derrota 0 pontos.

#Observação: se a quantidade de gols marcados numa partida for maior que a de sofridos, o time venceu. 
#Caso seja igual, o time empatou e se for menor, o time perdeu. Para calcular o aproveitamento devemos 
#fazer a razão entre a pontuação do time pela pontuação máxima que ele poderia receber.

gols = [3, 2, 3, 2, 1, 0, 0]
contra = [1, 3, 4, 2, 1, 0, 2]

def calcula_pontos(gols_pro, gols_contra):
    # Calcula o saldo de cada partida
    saldos = list(map(lambda x, y: x - y, gols_pro, gols_contra)) 
    
    pontos_total = []
    for saldo in saldos: # Mudei o nome para 'saldo' para não confundir com a lista 'gols'
        if saldo >= 1:   # Se o saldo for positivo, é vitória
            pontos_total.append(3)
        elif saldo == 0:
            pontos_total.append(1)
        else:
            pontos_total.append(0)
            
    return pontos_total # Devolve a lista preenchida

# Para ver o resultado, chamamos a função e guardamos numa variável
resultado = calcula_pontos(gols, contra)
pontos_total = sum(resultado)
aproveitamento = round(100 * pontos_total / (len(gols) * 3),2)

print (aproveitamento, "%")





# ===================== ESTRUTURAS DE DADOS =====================

'''Você iniciou um estágio em uma empresa que trabalha com processamento de linguagem natural (NLP). 
Sua líder requisitou que você criasse um trecho de código que recebe uma frase digitada pela pessoa 
usuária e filtre apenas as palavras com tamanho maior ou igual a 5, exibindo-as em uma lista. Essa 
demanda é voltada para a análise do padrão de comportamento de pessoas na escrita de palavras acima 
dessa quantidade de caracteres.

Dica: utilize as funções lambda e filter() para filtrar essas palavras. Lembrando que a função 
embutida filter() recebe uma função (no nosso exemplo uma função lambda) e filtra um iterável de 
acordo com a função. Para tratar a frase use replace() para trocar a ',' '.', '!' e '?' por espaço.

Use a frase "Aprender Python aqui na Alura é muito bom" para testar o código.'''

frase = input("Digite sua frase: ")
frase = frase.replace(',', ' ').replace('!', ' ').replace('?', ' ').replace('.', ' ')
palavras = frase.split()
grandes = list(filter(lambda t: len(t) >= 5, palavras))
grandes




# ===================== ESTRUTURA DE DADOS/ (LIST COMPREHENSION, DIRC COMPREHENSION) =====================

nomes = ['Caio', 'Otavio', "Dioguinho", "Serginho", 'DonaldTrump', 'Mika', "Garotao", 'Cley', "Diorgines"]
numeros = [2,33,44,55,66,32,12,434,65]
grandes = [n.upper() for n in nomes]
sorma = [nu + 4 for nu in numeros if nu > 50]

sorma


from random import randint 

cadastro_nomes = [(nome, nome[0]+ str(randint(0,999))) for nome in nomes if len(nome) >=5]
cadastro_nomes



#1. Crie um código para imprimir a soma dos elementos de cada uma das listas contidas na seguinte lista:
lista_de_listas = [[4,6,5,9], [1,0,7,2], [3,4,1,8]]
soma_das_listas = [sum(sublista) for sublista in lista_de_listas]

soma_das_listas


#2. Crie um código para gerar uma lista que armazena o terceiro elemento de cada tupla contida na seguinte lista de tuplas:

lista_de_tuplas = [('Pedro', 1.74, 81), ('Júlia', 1.65, 67), ('Otávio', 1.81, 83)]

terceiro_tupla = [tupla[2] for tupla in lista_de_tuplas]
terceiro_tupla


#3. A partir da lista: lista = ['Pedro', 'Júlia', 'Otávio', 'Eduardo'], crie um código para gerar uma lista de tuplas em que 
#cada tupla tenha o primeiro elemento como a posição do nome na lista original e o segundo elemento sendo o próprio nome.

lista = ['Pedro', 'Júlia', 'Otávio', 'Eduardo']

finallist = [(str(len(nome[0]))+nome).upper() for nome in lista]

finallist


#4. Crie uma lista usando o list comprehension que armazena somente o valor numérico de cada tupla caso o primeiro elemento seja 
#'Apartamento', a partir da seguinte lista de tuplas:

aluguel = [('Apartamento', 1700), ('Apartamento', 1400), ('Casa', 2150), ('Apartamento', 1900), ('Casa', 1100)]

valornum = [valor[1] for valor in aluguel if valor[0] == 'Apartamento']
valornum


#5. Crie um dicionário usando o dict comprehension em que as chaves estão na lista meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 
#'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez'] e os valores estão em despesa = [860, 490, 1010, 780, 900, 630, 590, 770, 620, 560, 840, 360].

meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez']
despesa = [860, 490, 1010, 780, 900, 630, 590, 770, 620, 560, 840, 360]

#saldoanual = {meses[i]: despesa[i] for i in range(len(meses))}

saldoanual = {mes:valor for mes, valor in zip (meses, despesa)}
saldoanual2 = {meses[i]:despesa[i] for i in range(len(meses))}

saldoanual, saldoanual2


#6. Uma loja possui um banco de dados com a informação de venda de cada representante e de cada ano e precisa filtrar somente os dados do ano 2022 com venda 
#maior do que 6000. A loja forneceu uma amostra contendo apenas as colunas com os anos e os valores de venda para que você ajude a realizar a filtragem dos 
#dados a partir de um código: Crie uma lista usando list comprehension para filtrar os valores de 2022 e que sejam maiores que 6000.

vendas = [('2023', 4093), ('2021', 4320), ('2021', 5959), ('2022', 8883), ('2023', 9859), ('2022', 5141), ('2022', 7688), ('2022', 9544), ('2023', 4794), 
          ('2021', 7178), ('2022', 3030), ('2021', 7471), ('2022', 4226), ('2022', 8190), ('2021', 9680), ('2022', 5616)]

filtro = [venda for venda in vendas if venda[0] == '2022' and venda[1] >= 6000]
filtro


#7. Uma clínica analisa dados de pacientes e armazena o valor numérico da glicose em um banco de dados e gostaria de rotular os dados da seguinte maneira:

#Glicose igual ou inferior a 70: 'Hipoglicemia'
#Glicose entre 70 a 99: 'Normal'
#Glicose entre 100 e 125: 'Alterada'
#Glicose superior a 125: 'Diabetes'
#A clínica disponibilizou parte dos valores e sua tarefa é criar uma lista de tuplas usando list comprehension contendo o rótulo e o valor da glicemia em cada tupla.

glicemia = [129, 82, 60, 97, 101, 65, 62, 167, 87, 53, 58, 92, 66, 120, 109, 62, 86, 96, 103, 88, 155, 52, 89, 73]

resultados = [('Hipoglicemia', g) if g <= 70 else
               ('Normal', g) if g <= 99 else
                ('Alterada', g) if g <= 125 else
                 ('Diabetes', g) for g in glicemia]


print(resultados)


#8. Um e-commerce possui as informações de id de venda, quantidade vendida e preço do produto divididos nas seguintes listas:
#O e-commerce precisa estruturar esses dados em uma tabela contendo o valor total da venda, que é obtida multiplicando a quantidade 
#pelo preço unitário. Além disso, a tabela precisa conter um cabeçalho indicando as colunas: 'id', 'quantidade', 'preco' e 'total'.

#Crie uma lista de tuplas em que cada tupla tenha id, quantidade, preço e valor total, na qual a primeira tupla é o cabeçalho da tabela.

id = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
quantidade = [15, 12, 1, 15, 2, 11, 2, 12, 2, 4]
preco = [93.0, 102.0, 18.0, 41.0, 122.0, 14.0, 71.0, 48.0, 14.0, 144.0]
cabecalho = [('Id', 'Quantidade', 'Preço', 'Total')]
#resultado = [(id[i],quantidade[i], preco[i], quantidade[i] * preco[i]) for i in range(len(id))]
resultado = [(i, q, p, q*p) for i, q, p in zip(id, quantidade, preco)]

#cabecalho += resultado


#O e-commerce agora quer aplicar um desconto de 10% no valor Total, mas apenas para as vendas onde o Total foi maior que 1000.

resultado


resultado_desconto = [(i, q, p, (q*p - q*p * (10/100)) if q*p >= 1000 else q*p) for i, q, p in zip(id, quantidade, preco)]

cabecalho += resultado_desconto
cabecalho



#9. Uma empresa possui filiais espalhadas nos Estados da região Sudeste do Brasil. Em uma das tabelas de cadastro das filiais 
#há uma coluna contendo a informação de qual é o Estado a que pertence: estados = ['SP', 'ES', 'MG', 'MG', 'SP', 'MG', 'ES', 
#'ES', 'ES', 'SP', 'SP', 'MG', 'ES', 'SP', 'RJ', 'MG', 'RJ', 'SP', 'MG', 'SP', 'ES', 'SP', 'MG'].

#A empresa sempre está abrindo novas filiais, de modo que a tabela está constantemente recebendo novos registros e o gestor gostaria 
#de possuir a informação atualizada da quantidade de filiais em cada Estado.

#A partir da coluna com a informação dos Estados, crie um dicionário usando dict comprehension com a chave sendo o nome de um Estado 
#e o valor sendo a contagem de vezes em que o Estado aparece na lista.
estados = ['SP', 'ES', 'MG', 'MG', 'SP', 'MG', 'ES', 'ES', 'ES', 'SP', 'SP', 'MG', 'ES', 'SP', 'RJ', 'MG', 'RJ', 'SP', 'MG', 'SP', 'ES', 'SP', 'MG']



numfiliais = {e : estados.count(e) for e in set(estados)}

numfiliais



#10. Nessa mesma tabela de cadastro de filiais, há uma coluna com as informações da quantidade de pessoas colaboradoras e o(a) gestor(a)

#gostaria de ter um agrupamento da soma dessas pessoas para cada estado. As informações contidas na tabela são:



#A partir da lista de tuplas, crie um dicionário em que as chaves são os nomes dos Estados únicos e os valores são as listas com o número

#de colaboradores(as) referentes ao Estado. Crie também um dicionário em que as chaves são os nomes dos Estados e os valores são a soma de

#colaboradores(as) por Estado.


funcionarios = [('SP', 16), ('ES', 8), ('MG', 9), ('MG', 6), ('SP', 10), ('MG', 4), ('ES',9), ('ES', 7), ('ES', 12), ('SP', 7), ('SP', 11), 
                ('MG',8), ('ES',8), ('SP',9), ('RJ', 13), ('MG', 5), ('RJ', 9), ('SP', 12), ('MG', 10), ('SP', 7), ('ES', 14), ('SP', 10), ('MG', 12)]


#dic_de_listas = {estado[0] : [pessoa[1] for pessoa in set(funcionarios)] for estado in set(funcionarios)}

#dic_de_listas]

estadosunicos = set(estado[0] for estado in funcionarios)
estadosunicos

dic_colaboradores = {
    e: [v for est, v in funcionarios if est == e] 
    for e in estadosunicos
}

dic_soma_colaboradores = {
    e : sum(v for est, v in funcionarios if est == e) 
    for e in estadosunicos
}

dic_soma_colaboradores


#1. Crie um código para imprimir a soma dos elementos de cada uma das listas contidas na seguinte lista:
lista_de_listas = [[4,6,5,9], [1,0,7,2], [3,4,1,8]]

soma_de_listas = [sum(a) for a in lista_de_listas]

soma_de_listas


#2. Crie um código para gerar uma lista que armazena o terceiro elemento de cada tupla contida na seguinte lista de tuplas:

lista_de_tuplas = [('Pedro', 1.74, 81), ('Júlia', 1.65, 67), ('Otávio', 1.81, 83)]

terceiro_da_tupla = [v for x,y,v in lista_de_tuplas]

terceiro_da_tupla


#3. A partir da lista: lista = ['Pedro', 'Júlia', 'Otávio', 'Eduardo'], crie um código para gerar uma lista de tuplas em que 
#cada tupla tenha o primeiro elemento como a posição do nome na lista original e o segundo elemento sendo o próprio nome.

lista = ['Pedro', 'Júlia', 'Otávio', 'Eduardo']

listinha = [(i,lista[i]) for i in range(len(lista))]

listinha


#4. Crie uma lista usando o list comprehension que armazena somente o valor numérico de cada tupla caso o primeiro elemento seja 
#'Apartamento', a partir da seguinte lista de tuplas:

aluguel = [('Apartamento', 1700), ('Apartamento', 1400), ('Casa', 2150), ('Apartamento', 1900), ('Casa', 1100)]


valores1 = [v for t, v in aluguel if t == "Apartamento"]

valores1


#5. Crie um dicionário usando o dict comprehension em que as chaves estão na lista meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 
#'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez'] e os valores estão em despesa = [860, 490, 1010, 780, 900, 630, 590, 770, 620, 560, 840, 360].

meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez']
despesa = [860, 490, 1010, 780, 900, 630, 590, 770, 620, 560, 840, 360]

dic_despesas = {m:v for m, v in zip(meses, despesa)}

dic_despesas


#6. Uma loja possui um banco de dados com a informação de venda de cada representante e de cada ano e precisa filtrar somente os dados do ano 2022 com venda 
#maior do que 6000. A loja forneceu uma amostra contendo apenas as colunas com os anos e os valores de venda para que você ajude a realizar a filtragem dos 
#dados a partir de um código: Crie uma lista usando list comprehension para filtrar os valores de 2022 e que sejam maiores que 6000.

vendas = [('2023', 4093), ('2021', 4320), ('2021', 5959), ('2022', 8883), ('2023', 9859), ('2022', 5141), ('2022', 7688), ('2022', 9544), ('2023', 4794), 
          ('2021', 7178), ('2022', 3030), ('2021', 7471), ('2022', 4226), ('2022', 8190), ('2021', 9680), ('2022', 5616)]

vendasaltas = [x[1] for x in vendas if x[0] == '2022' and x[1] >= 6000]

vendasaltas





#7. Uma clínica analisa dados de pacientes e armazena o valor numérico da glicose em um banco de dados e gostaria de rotular os dados da seguinte maneira:

#Glicose igual ou inferior a 70: 'Hipoglicemia'
#Glicose entre 70 a 99: 'Normal'
#Glicose entre 100 e 125: 'Alterada'
#Glicose superior a 125: 'Diabetes'
#A clínica disponibilizou parte dos valores e sua tarefa é criar uma lista de tuplas usando list comprehension contendo o rótulo e o valor da glicemia em cada tupla.

glicemia = [129, 82, 60, 97, 101, 65, 62, 167, 87, 53, 58, 92, 66, 120, 109, 62, 86, 96, 103, 88, 155, 52, 89, 73]


result = [("Hipoglicemia", x) if x <= 70 else
          ("Normal", x) if x <= 99 else
          ("Alterada", x) if x <= 125 else
          ("Diabetes", x)  
          for x in glicemia]

result


#8. Um e-commerce possui as informações de id de venda, quantidade vendida e preço do produto divididos nas seguintes listas:
#O e-commerce precisa estruturar esses dados em uma tabela contendo o valor total da venda, que é obtida multiplicando a quantidade 
#pelo preço unitário. Além disso, a tabela precisa conter um cabeçalho indicando as colunas: 'id', 'quantidade', 'preco' e 'total'.

#Crie uma lista de tuplas em que cada tupla tenha id, quantidade, preço e valor total, na qual a primeira tupla é o cabeçalho da tabela.

id = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
quantidade = [15, 12, 1, 15, 2, 11, 2, 12, 2, 4]
preco = [93.0, 102.0, 18.0, 41.0, 122.0, 14.0, 71.0, 48.0, 14.0, 144.0]


cabeca = [('Id', 'Quantidade', 'Preco', 'Total')]
juntao = [(x, y, z, y*z) for x, y, z in zip(id, quantidade, preco)]

cabeca += juntao

cabeca


#9. Uma empresa possui filiais espalhadas nos Estados da região Sudeste do Brasil. Em uma das tabelas de cadastro das filiais 
#há uma coluna contendo a informação de qual é o Estado a que pertence: estados = ['SP', 'ES', 'MG', 'MG', 'SP', 'MG', 'ES', 
#'ES', 'ES', 'SP', 'SP', 'MG', 'ES', 'SP', 'RJ', 'MG', 'RJ', 'SP', 'MG', 'SP', 'ES', 'SP', 'MG'].

#A empresa sempre está abrindo novas filiais, de modo que a tabela está constantemente recebendo novos registros e o gestor gostaria 
#de possuir a informação atualizada da quantidade de filiais em cada Estado.

#A partir da coluna com a informação dos Estados, crie um dicionário usando dict comprehension com a chave sendo o nome de um Estado 
#e o valor sendo a contagem de vezes em que o Estado aparece na lista.
estados = ['SP', 'ES', 'MG', 'MG', 'SP', 'MG', 'ES', 'ES', 'ES', 'SP', 'SP', 'MG', 'ES', 'SP', 'RJ', 'MG', 'RJ', 'SP', 'MG', 'SP', 'ES', 'SP', 'MG']

dic_estados = {e : estados.count(e) for e in set(estados)}
contagem = estados.count('SP')
contagem