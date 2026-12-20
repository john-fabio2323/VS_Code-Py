import statistics
import math
import random

import json
import os

ARQUIVO_DADOS = "dados_banco.json"


def carregar_dados():
    if os.path.exists(ARQUIVO_DADOS):
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            return dados["nome"], dados["senha"], dados["saldo"], dados["itens"]
    return None, None, 1200.0, []


def salvar_dados(nome, senha, saldo, itens):
    dados = {
        "nome": nome,
        "senha": senha,
        "saldo": saldo,
        "itens": itens
    }
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)



print("\033[1;33m",end="")
#=================================================
#=================CODIGO DO BANCO=================
#=================================================
nome, senha, Saldo, Itens = carregar_dados()


def criar_login(nome,senha):
    
    especiais = "!@#$%&*+-/.,"
    while True:
        if not senha and not nome:
            maior_que_8 = False
            tem_maiuscula = False
            tem_minuscula = False
            tem_numero = False
            tem_especiais = False

            print("\n=====Criar conta=====")
            print("Sua senha deve conter:")
            print(f"\nTer mais que oito digitos: {maior_que_8}")
            print(f"Ter pelo menos 1 letra maiuscula")
            print(f"Ter pelo menos 1 letra minuscula")
            print(f"Ter pelo menos 1 numero")
            print(f"Ter pelo menos 1 caractere especial")

            nome = str(input("\nDigite seu nome: ")).strip()
            senha = input("Digite sua senha: ")

            if len(senha) >= 8:
                maior_que_8 = True
            for i in senha:
                if i.isupper():
                    tem_maiuscula = True
                if i.islower():
                    tem_minuscula = True
                if i.isnumeric():
                    tem_numero = True
                if i in especiais:
                    tem_especiais = True
            if maior_que_8 and tem_numero and tem_maiuscula and tem_minuscula and tem_especiais:
                print(f"\n{senha} é uma senha forte")
                print(f"\nTem mais que oito digitos: {maior_que_8}")
                print(f"Tem pelo menos 1 letra maiuscula: {tem_maiuscula}")
                print(f"Tem pelo menos 1 letra minuscula: {tem_minuscula}")
                print(f"Tem pelo menos 1 numero: {tem_numero}")
                print(f"Tem caractere especial: {tem_especiais}")
                print("\n======Conta criada com sucesso=======")

            else:
                print(f"\n{senha} é uma senha fraca")
                print(f"\nTem mais que oito digitos: {maior_que_8}")
                print(f"Tem pelo menos 1 letra maiuscula: {tem_maiuscula}")
                print(f"Tem pelo menos 1 letra minuscula: {tem_minuscula}")
                print(f"Tem pelo menos 1 numero: {tem_numero}")
                print(f"Tem pelo menos 1 caractere especial: {tem_especiais}")
                nome = None
                senha = None
                continue
        if senha and nome:
            print("\n=====Faça o login=====")
            l_nome = str(input("Digite seu nome: ")).strip()
            l_senha = input("Digite sua senha: ")
            if l_nome == nome and l_senha == senha:
                print("\nAcesso liberado!")
                break
            else:
                print("\nAcesso negado!")

    return nome, senha
def depositar(saldo_atual, Item_armazenar):
        opcao = None
        deposito = saldo_atual
        Item_armazenar = Item_armazenar
        while opcao != 0:
            print("\n===Deposito===")
            print("1 - Depositar Dinheiro")
            print("2 - Depositar Item")
            print("0 - Voltar para o banco")
            try:
                opcao = int(input("\nDigite uma opção: "))
                resposta = ""
                if opcao == 1:
                    while resposta != "sair":
                        print("\n===Deposito de Dinheiro===")
                        depositar = float(input("Quanto você deseja depositar?: "))
                        if depositar > 0:
                            deposito = saldo_atual + depositar
                            print(f"Seu Saldo atual agora é: {deposito}")
                        else:
                            print("\nDeposito não pode ser negativo ou zerado")
                            deposito = saldo_atual
                        
                        resposta = str(input("\nDeseja sair ou continuar depositando?: ")).strip().lower()
                        if resposta == "sair":
                            print("\nVoltando para o Deposito...")

                        else:
                            print("\nContinuando...")
                            saldo_atual = deposito
                    
                elif opcao == 2:
                    while resposta != "sair":
                        print("\n===Deposito de Item===")
                        print(f"\nSeu itens atuais: {Item_armazenar}")
                        item_depositar = str(input("Qual item você quer depositar?: ")).strip()
                        if item_depositar == "":
                            print("\nVocê não armazenou nada")
                            continue
                        elif item_depositar in Item_armazenar:
                            print(f"\nO item '{item_depositar}' já existe na lista")
                            continue                        
                        else:
                            Item_armazenar.append(item_depositar)
                            print(f"Você armazenou o {item_depositar}!")
                        resposta = str(input("\nDeseja sair ou continuar armazenando?: ")).strip().lower()
                        if resposta == "sair":
                            print("\nVoltando para o Deposito...")
                        else:
                            print("\nContinuando...")

                elif opcao == 0:
                    print("\nVoltando para o banco...")
                    break
                else:
                    print("\nOpção Invalida")
            except ValueError:
                print("\nDigite um numero válido")
        
        return deposito, Item_armazenar         

def sacar(saldo_atual,lista_remover):
    opcao = None
    saque = saldo_atual
    lista_remover = lista_remover
    while opcao != 0:
        print("\n===Saque===")
        print("1 - Sacar Dinheiro")
        print("2 - Sacar Item")
        print("0 - Voltar para o banco")
        try:
            opcao = int(input("\nDigite uma opção: "))
            resposta = ""
            if opcao == 1:
                while resposta != "sair":
                    print("\n===Sacar Dinheiro===")
                    print(f"Saldo atual: {saldo_atual}")
                    sacar = float(input("\nQuanto você deseja sacar?: "))
                    if sacar > saldo_atual:
                        print("\nErro! saldo insuficiente.")
                    else:
                        saque = saldo_atual - sacar
                        print(f"\nO saldo atual agora é: {saque}")
                    resposta = str(input("\nDeseja sair ou continuar sacando?: "))
                    if resposta == "sair":
                        print("\nVoltando para o Saque...")
                    else:
                        print("Continuando...")
            elif opcao == 2:
                while resposta != "sair":
                    if not lista_remover:
                        print("\nVocê não tem nenhum item para retirar")
                        break
                    print(f"\nSeu itens atuais: {lista_remover}")
                    item = input("Informe o item que deseja retirar: ").strip()
                    if item in lista_remover:
                        lista_remover.remove(item)
                        print(f"\nVocê retirou o: {item}")
                    else:
                        print(f"\nO item '{item}' não foi encontrado na lista.")

                    resposta = str(input("\nDeseja sair ou continuar sacando itens?: ")).strip().lower()
                    if resposta == "sair":
                        print("\nVoltando para o Saque...")
                    else:
                        print("\nContinuando...")
            elif opcao == 0:
                print("\nVoltando para o banco...")
            else:
                print("\nOpção inválida")    
        except ValueError:
            print("\nErro! Digite um numero válido.")
    return saque, lista_remover

def banco(nome,senha,Saldo,Itens):
    nome, senha = criar_login(nome,senha)
    salvar_dados(nome, senha, Saldo, Itens)
    while True:
        print("\n=================")
        print("======Banco======")
        print("=================")
        print(f"Bem vindo de volta {nome}!")
        print("\n1 - Saldo")
        print("2 - Depositar")
        print("3 - Sacar")
        print("0 - Voltar para o menu")
        try:
            opcao = int(input("\nDigite uma opção: "))
            if opcao == 1:
                print(f"\nSaldo atual: {Saldo}")
                print(f"Itens armazenados: {Itens}")
            elif opcao == 2:
                Saldo, Itens = depositar(Saldo, Itens)
                salvar_dados(nome, senha, Saldo, Itens)
            elif opcao == 3:
                Saldo, Itens = sacar(Saldo, Itens)
                salvar_dados(nome, senha, Saldo, Itens)
            elif opcao == 0:
                print("Voltando para o menu...")
                return nome,senha,Saldo,Itens
            else:
                print("Opção Inválida")
        except ValueError:
            print("Erro! Digite um numero válido.")
#=================================================
#=================================================
#=================================================
#=================================================
def bhaskara(a, b, c):
    
    delta = (b ** 2) - (4*a*c)
    
    if delta < 0:
        print(f"\nDelta negativo: {delta}")
        return
    
    raiz = math.sqrt(delta)
    b1 = -(b)
    b3 = 2*a
    x1 = (b1 + raiz)/b3
    x2 = (b1 - raiz)/b3
    
    Xv = -b/(2*a)
    Yv = -delta/(4*a)


    print(f"\no delta é {delta:.2f}")
    print(f"raiz é {raiz:.2f}")
    print(f"o -b então fica -({b:.2f}) assim {b1:.2f}")
    print(f"x1 (usando+) {b1:.2f} + {raiz:.2f} dividido por {b3:.2f} assim o resultado será: {x1:.2f}")
    print(f"x2 (usando-) {b1:.2f} - {raiz:.2f} dividido por {b3:.2f} assim o resultado será: {x2:.2f}")
    print(f"final = [{x1:.2f},{x2:.2f}]")
    print(f"verices do eixo X: {Xv:.2f}")
    print(f"verices do eixo Y: {Yv:.2f}")
def calcular_media():
    print("\n=====Calculo de Média=====")
    frase = ""
    while frase != "sair":
        numeros = []
        while True:
            try:
                a = int(input("\nDigite um numero: "))
                numeros.append(a)
                print(f"Numeros: {numeros}")
            except ValueError:
                print("\nDigite um numero ou letra valido")
                continue
            
            frase = str(input("\nDeseja sair ou continuar adicionando mais numeros?: ")).strip().lower()
            if frase == "sair":
                break
    print("\n===Resultados===")
    print(f"Media: {statistics.mean(numeros):.2f}")
    print(f"Mediana: {statistics.median(numeros)}")
    print(f"Moda: {statistics.mode(numeros)}")
    if len(numeros) > 1:
        print(f"Desvio Padrão: {statistics.stdev(numeros):.2f}")
    else:
        print("Desvio padrão: precisa de pelo menos 2 números")
def calcular_area():
    while True:
        print("\n=====Cálculo de Àrea=====")
        print("1 - Quadrado")
        print("2 - Retângulo")
        print("3 - Triângulo")
        print("4 - Círculo")
        print("0 - Voltar ao Menu")
        try:
            opcao = int(input("Escolha uma opção: "))
            
            if opcao == 1:
                print("\n===Àrea do Quadrado===")
                lado = float(input("\nDigite o lado do Quadrado: "))
                if lado <= 0:
                    print("\nMedida Inválida")
                    continue
                print(f"\nÀrea do Quadrado é: {lado ** 2 :.2f}")
            elif opcao == 2:
                print("\n===Àrea do Retângulo===")
                base = float(input("\nInforme a base do Retângulo: "))
                altura = float(input("Informe a altura do Retângulo: "))
                if base <= 0 or altura <= 0:
                    print("\nMedida Inválida")
                    continue
                print(f"\nA Àrea do Retangulo é {base * altura :.2f}")
            elif opcao == 3:
                print("\n===Àrea do Triângulo===")
                base = float(input("\nInforme a base do Triângulo: "))
                altura = float(input("Informe a altura do Triângulo: "))
                if base <= 0 or altura <= 0:
                    print("\nMedida Inválida")
                    continue
                print(f"\nA Àrea do Triangulo é: {(base * altura) / 2 :.2f}")
            elif opcao == 4:
                print("\n===Àrea do Círculo===")
                raio = float(input("\nInforme o raio do Círculo: "))
                if raio <= 0:
                    print("\nMedida Inválida")
                    continue
                print(f"\nA Àrea do Círculo é: {math.pi * (raio ** 2):.2f}")
            elif opcao == 0:
                print("\nVoltando para o menu...")
                break
            else:
                print("\nOpção Inválida")
                
        except ValueError:
            print("\nDigite um numero valido!")
def calcular_juros():
    while True:
        print("\n=====Calcular Juros=====")
        print("1 - Juros Simples")
        print("2 - Juros Compostos")
        print("0 - Voltar ao Menu")
        try:
            opcao = int(input("Digite uma opção: "))
            
            if opcao == 1:
                print("\n===Juros Simples===")
                capital = float(input("Digite o capital: "))
                taxa = float(input("Digite a taxa: "))
                tempo = float(input("Digite o tempo: "))
                if capital <= 0 or taxa <= 0 or tempo <= 0:
                    print("\nValor negativo ou zerado")
                    continue
                juros = capital * (taxa / 100) * tempo
                montante = capital + juros
                print(f"\nO Juro Simples é: {juros:.2f}")
                print(f"O montante é: {montante:.2f}")
            elif opcao == 2:
                print("\n===Juros Compostos===")
                capital = float(input("Digite o capital: "))
                taxa = float(input("Digite a taxa: "))
                tempo = float(input("Digite o tempo: "))
                if capital <= 0 or taxa <= 0 or tempo <= 0:
                    print("\nValor negativo ou zerado")
                    continue
                montante = capital * ((1 + (taxa / 100)) ** tempo)
                juros = montante - capital
                print(f"\nO Juro Composto é: {juros:.2f}")
                print(f"O Montante é: {montante:.2f}")
            elif opcao == 0:
                print("\nVoltando para o menu...")
                break
            else:
                print("\nOpção Inválida")
        except ValueError:
            print("\nDigite um numero válido!")
def verificar_primos():
    try:
        eh_primo = True
        n = int(input("\nDigite um numero: "))
        
        for i in range(2 , n):
            if n % i != 0:
                eh_primo = True
            elif n % i == 0:
                eh_primo = False
                break
        if eh_primo:
            print(f"\n{n} é primo")
        else:
            print(f"\n{n} não é primo")
    except ValueError:
        print("\nDigite um numero válido")
def sacar_notas():
    opcao = None
    while opcao != 'sim':
        print("\n===Saque de Dinheiro===")
        try:
            saque = int(input("\nQuanto você deseja sacar? R$: "))
        
            notas = [100, 50, 20, 10, 5 ,2 , 1]
            
            for nota in notas:
                qtd = saque // nota
                if qtd > 0:
                    print(f"{qtd} nota(s) de R$ {nota}")
                    saque %= nota
            opcao = str(input("\nDeseja voltar ao menu? (SIM ou NAO): ").strip().lower())
            if opcao == "sim":
                 print("Voltando para o menu...")
        except ValueError:
            print("\nDigite um numero valido")
def jokenpo():
    sair = ""
    player = 0
    maquina = 0
    empate = 0

    while sair != "sair":
        itens = ["pedra" ,"papel" , "tesoura"]
        computador = random.choice(itens).strip().lower()

        print("\n====JokenPo!=====")
        jogador = str(input("\nDigite pedra, papel ou tesoura: ")).strip().lower()
        
        jogadas_validas = ["pedra","papel","tesoura"]

        if (jogador == "pedra" and computador == "tesoura") or (jogador == "tesoura" and computador == "papel") or (jogador == "papel" and computador == "pedra"):
            print(f"\nVocê jogou {jogador} e a maquina {computador}.")
            print("Você ganhou")
            player += 1
        elif jogador == computador:
            empate += 1
            print(f"\nVocê jogou {jogador} e a maquina {computador}.")
            print("Empate")
        elif jogador != jogadas_validas:
            print("\nJogada inválida")
            continue
        else:
            print(f"\nVocê jogou {jogador} e a maquina {computador}.")
            print("Voce perdeu")
            maquina += 1

        print("\n====Placar====")
        print(f"Jogador: {player}")
        print(f"Maquina: {maquina}")
        print(f"Empates: {empate}")

        sair = str(input("\nDeseja sair ou continuar: ")).strip().lower()
        if sair == "sair":
            print("\nVoltando para o menu...")
        elif sair == "continuar":
            print("\nContinuando o jogo...")
        else:
            print("\nErro de digitação ou frase inválida")

while True:
    print("\n=========Python-Randoms===========")
    print("1 - Formula Quadratica")
    print("2 - Media,Mediana e Moda")
    print("3 - Calcular Àrea")
    print("4 - Calcular Juros")
    print("5 - Verificar numeros primos")
    print("6 - Saque de Dinheiro")
    print("7 - Banco")
    print("8 - JokenPo!")
    print("0 - Sair")
    try:
        opcao = int(input("\nDigite uma opção: "))
        
    except ValueError:
        print("\nDigite uma opção valida")
        continue
    if opcao == 1:
    
        try:
            A = float(input("\nDigite o valor de A: "))
            B = float(input("Digite o valor de B: "))
            C = float(input("Digite o valor de C: "))
            
        except ValueError:
            print("\nDigite um numero valido")
            continue
        if A == 0:
            print("\n'A' não pode ser igual a zero")
            continue
        
        bhaskara(A,B,C)
    elif opcao == 2:
        calcular_media()
    elif opcao == 3:
        calcular_area()
    elif opcao == 4:
        calcular_juros()
    elif opcao == 5:
        verificar_primos()
    elif opcao == 6:
        sacar_notas()
    elif opcao == 7:
        nome, senha, Saldo, Itens = banco(nome,senha,Saldo,Itens)
    elif opcao == 8:
        jokenpo()
    elif opcao == 0:
        print("\nEncerrando...")
        break
    else:
        print("\nOpção Invalida")


