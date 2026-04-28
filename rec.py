# COPIE E COLE ESTE ENUNCIADO NO TERMINAL EM UM ARQUIVO .py. Para executar no terminal use "python3 nome_arquivo.py"
# Use somente o Classroom e o GitHub. Uso do Google ou qualquer tipo de IA = zero!
# 1) (0,5 p) Crie variáveis para armazenar seu nome, nota da prova escrita, série e turma. Após isso, mostre no terminal uma mensagem personalizada se apresentando.
# Criando as variáveis

print (" olá mundo")
nome = "sofia de Amaral"
nota = 1.5
serie = 3
turma = "DSB"

print ("Olá! Meu nome é", nome, "sou da turma" ,turma, "da" ,serie, "e minha nota na prova foi" ,nota)

# 2) Lista com 3 atividades de final de semana
atividades = ["Caminhar no parque", "Cozinhar algo novo", "Ler contos curtos"]


# 3) (1,0 p) Crie uma condição que verifica se sua nota da prova é maior que a média 1,8.

if nota >= 1.8:
    print("Você ficou acima da média!")
else:
    print("Você ficou abaixo da média!")




# 4) (1,0 p) Crie uma função mostra no terminal a quantidade de litros de água que devem ser consumidos diariamente por uma pessoa. Depois execute a função colocando um peso como parâmetro.
# Para calcular, siga a fórmula: qtd_litros = 0,035 * peso.
def calcular_agua(peso):
    qtd_litros = 0.035 * peso
    print("A quantidade de água diária é:", qtd_litros, "litros")

calcular_agua(60)

# 5) (1,0 p) Crie um código que verifica se "estudar" existe na lista criada da questão 2. Use o laço de repetição que preferir. como inicinte 

if "estudar" in atividades:
    print("A palavra 'estudar' existe na lista.")
else:
    print("A palavra 'estudar' não foi encontrada.")
# 6) (1,0 p) Crie um laço de repetição que conta de 1 a 128, mas ao invés de somar 1 no contador, multiplique-o por 2.