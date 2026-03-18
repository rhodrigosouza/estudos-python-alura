
# ===================== ESTRUTURAS DE DADOS =====================

nomes = ['joao', 'marcos', 'tomé', 'dionisio']
notas = [34.3, 23.4, 34.0, 24.7]


plt.bar(x= nomes, height=notas)
plt.show()


from random import choice


estudante = choice(nomes)
estudante


notas = {'1a unidade': 6.7, '2a unidade': 10.0, '3a unidade':4.5, '4a unidade': 7.0}
notas



# ===================== LOOPS / ESTRUTURAS DE REPETIÇÃO =====================

soma = 0

for nota in notas.values():
    soma += nota

media = soma / len(notas)
media 



# ===================== FUNDAMENTOS / LÓGICA =====================

somatorio = sum(notas.values())
media = somatorio / len(notas)
media = round(media, 1)
media



# ===================== FUNÇÕES =====================

def media (x, y):
    return (x + y) / 2


numero = media (12, 23)
numero 

media (12,23)



# ===================== ESTRUTURAS DE DADOS E FUNÇÕES =====================

def medias(lista):
    calculo = sum(notas.values()) / len(notas)
    return calculo

medias(notas) 



# ===================== LOOPS / ESTRUTURAS DE REPETIÇÃO =====================

valores = []

for i in range (4):
    valor = float(input(f"Digite a nota {i+1}: "))
    valores.append(valor)

calculos = sum(valores) / len(valores)


def situacao (listona) :
    calculos = round(sum(listona) / len(listona), 1)
    if calculos >= 7:
        return (f'Aluno foi aprovado com média {calculos}') 
    else: 
        return (f'Aluno reprovado com média {calculos}')

def boletin (notinhas):
    media = sum(notinhas) / len(notinhas)
    if media >=7:
        status = 'Aprovado'
    else:
        status = "Reprovado"  
    return (media, status)   

boletin (valores)       



# ===================== ESTRUTURAS DE DADOS =====================

lista = [16, 14, 63, 65, 17, 99, 70, 11, 20, 48, 79, 32, 17, 89, 12, 25, 66]
soma_lista = sum(lista)



# ===================== LOOPS / ESTRUTURAS DE REPETIÇÃO =====================

#Para atender a uma demanda de uma instituição de ensino para a análise do desempenho de seus(suas) 
#estudantes, você precisa criar uma função que receba uma lista de 4 notas e retorne:

#a média das notas
#a maior nota
#a menor nota
#situação (Aprovado(a) ou Reprovado(a))

notas = []

for i in range (1,5):
    notas.append(float(input(f'Digite sua nota {i}')))

def calc_notas (score):
    nota_min = min(score)
    nota_max = max(score)
    media = sum(score)/len(score)
    if media >= 7:
        situacao = 'aprovado'
    else:
        situacao = 'reprovado'
    
    print(f'O aluno teve nota maxima de {nota_max} e nota minima de {nota_min}, média de {media}. Situação: {situacao}')

calc_notas(notas)