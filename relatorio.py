import os
#OBS!!! algumas palavras estão sem acento para evitar que alguns caracteres não apareceçam no terminal de forma indesejada

# Lista de disciplinas
disciplinas = [
    "Portugues",
    "Matematica",
    "Historia",
    "Ciencias",
    "Artes",
    "Educacao Fisica",
    "Ingles",
    "Geografia"  
]

# define o local da pasta de relatorios
caminhoRelatorios = "C:/relatorios"

# Lista de alunos por disciplina1
filas = [[], [], [], [], [], [], [], []]  # Mesma ordem que 'disciplinas'

# Função para transformar número do período em texto
def periodo_texto(num):
    return {1: "Manhã", 2: "Tarde", 3: "Noite"}.get(num, "Desconhecido")
1

# Programa principal
while True:
    # "\033[1;32m \033[0m" deixa a coloração do texto selecionado da cor verde
    print("\033[1;32m==========================================\033[0m")
    print("\033[1;32m=====\033[0m SISTEMA DE CADASTRO DE ALUNOS \033[1;32m======\033[0m")
    print("\033[1;32m==========================================\033[0m")
    print("\033[1;32m1\033[0m - Escolher disciplina e cadastrar aluno")
    print("\033[1;32m2\033[0m - Sair e mostrar relatório")
    opcao = input("Opção: ")

    if opcao == "1":
        # Menu de disciplinas
        print("\033[1;32m==========================================\033[0m")
        print("\033[1;32m=====\033[0m   MENU    DE    DISCIPLINAS   \033[1;32m======\033[0m")
        print("\033[1;32m==========================================\033[0m")

        #lista todas as disciplinas disponiveis
        for i in range(len(disciplinas)):
            print(f"\033[1;32m{i + 1}\033[0m - {disciplinas[i]}")

        # faz a verificação da resposta digitada
        while True:
            escolha = input("Escolha a disciplina (número): ")
            if escolha.isdigit():
                escolha = int(escolha)
                if 1 <= escolha <= len(disciplinas):
                    indice_disciplina = escolha - 1           
                else:
                    print("Escolha inválida.")
                    continue
                break
            else:
                print("Escolha inválida.")
                continue

        # Cadastro do aluno(nome, ra, turma, nota, media, advertencias, suspensoes e faltas)
        while True:
            nome = input("Nome: ").strip()
            if nome.replace(" ", "").isalpha():  # Permite espaços no nome
                break
            else:
                print("Erro! Digite apenas letras para o nome.")
        # cadastro de ra do aluno
        ra = input("RA: ").strip()
        # cadastro da turma do aluno
        turma = input("Turma: ").strip()

        # Período
        while True:
            periodo = input("Digite seu período:\n1 - Manhã\n2 - Tarde\n3 - Noite\n")
            if periodo.isdigit():
                periodo = int(periodo)
                if periodo in [1, 2, 3]:
                    break
                else:
                    print("Erro! Opção inválida.")
            else:
                print("Erro! Digite um número válido.")

        # Notas
        notas = []
        for i in range(2):
            while True:
                nota_str = input(f"Digite a nota {i + 1} (0 a 10): ")
                try:
                    nota = float(nota_str)
                    if 0 <= nota <= 10:
                        notas.append(nota)
                        break
                    else:
                        print("Nota fora do intervalo (0 a 10).")
                except ValueError:
                    print("Digite um número válido.")
         #media do aluno
        media = sum(notas) / len(notas)

        #faltas do aluno
        while True:
            faltas = input("Número de faltas: ")
            if faltas.isdigit():
                break
            else:
                print("Erro! resposta inválida.")
        #advertencias do aluno
        while True:
            advertencias = input("Número de advertências: ")
            if advertencias.isdigit():
                break
            else:
                print("Erro! resposta inválida.")
        #suspensoes do aluno
        while True:
            suspensoes = input("Número de suspensões: ")
            if suspensoes.isdigit():
                break
            else:
                print("Erro! resposta inválida.")

        # Salvar aluno na lista
        aluno = [nome, ra, turma, periodo, notas, media, faltas, advertencias, suspensoes]
        filas[indice_disciplina].append(aluno)
        print(f"Aluno {nome} cadastrado com média {round(media, 2)}")

        # Salvar em arquivo .txt
        nome_arquivo = os.path.join(caminhoRelatorios, disciplinas[indice_disciplina].replace(" ", "_") + ".txt")
        
        #cabeçalho dos relatorios
        cabecalho = f"Lista de alunos - {disciplinas[indice_disciplina]}\n"

        # abre o arquivo para verificar se a algum conteudo 
        try:
            with open(nome_arquivo, "r", encoding="UTF-8") as f:
                conteudo = f.read()
        except FileNotFoundError:
            conteudo = "" # se o arquivo ainda nao existe, criamos do zero                

        #Cria e atualiza o arquivo, permitindo inserir mais alunos sem sobrescrever os alunos anteriores
        with open(nome_arquivo, "a", encoding="utf-8") as f:
            #caso o relatorio nao possua o cabeçalho, adiciona um
            if cabecalho not in conteudo:
                f.write(cabecalho)
            #adiciona as informações do aluno
            for a in filas[indice_disciplina]:
               f.write("-" * 50 + "\n")
               f.write(
                f"Nome: {a[0]}, RA: {a[1]}, Turma: {a[2]}, Periodo: {periodo_texto(a[3])}, "
                f"Notas: {a[4]}, Media: {round(a[5], 2)}, Faltas: {a[6]}, "
                f"Advertencias: {a[7]}, Suspensoes: {a[8]}\n"
            )
               
    #por fim, caso o usuario saia do programa, mostra todos os alunos cadastrados salvos e finaliza o programa.
    elif opcao == "2":
        print("\033[1;32m==========================================\033[0m")
        print("\033[1;32m=====\033[0m   RELATORIO DE ALUNOS   \033[1;32m======\033[0m")
        print("\033[1;32m==========================================\033[0m")
        for i in range(len(disciplinas)):
            if len(filas[i]) > 0: #caso haja alunos nessa disciplina
                print(f"\n--- Disciplina: {disciplinas[i]} ---")
                for aluno in filas[i]:
                    print(f"Aluno: {aluno[0]}, turma: {aluno[2]}, periodo: {periodo_texto(aluno[3])}, RA: {aluno[1]} cadastrado na materia: {disciplinas[i]}")
                    print(f"Notas: {aluno[4]}, Media: {round(aluno[5], 2)}")
                    print(f"Faltas: {aluno[6]}, Advertencias: {aluno[7]},  Suspensoes: {aluno[8]}")
                    print("-----------------------------------------------")
        print("Programa encerrado.")
        break
    else:
        print("opção inválida!")



