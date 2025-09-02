import os # Serve para trazer para o seu programa a funcionalidade de outro arquivo (um módulo ou pacote)

# Função para limpar a tela (Windows/Linux/Mac)
def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


# Esse pequeno projeto foi feito para entender os básicos e funcamentos da linguagem Python
# Não utiliza Funções, não Grava em Arquivo e não está conectado a nenhum Servidor


contatos = []  # Lista vazia

menuRodando = True # Booleana responsável por controlar o menu While abaixo
while menuRodando:
    limpar_tela()
    print("\n--- Menu Principal ---")
    print("1) Adicionar Contatos")
    print("2) Listar Contatos")
    print("3) Editar Contatos")
    print("4) Remover Contatos")
    print("5) Sair do Programa")

    escolha = input("\nFaça sua escolha!\n").strip() # Usuário faz sua escolha. O .strip() remove espaços extras no começo e no fim da entrada

    if escolha == '1': # Adicionar Contatos ------------------------------------------------------------------------------------------------------------------------------
        limpar_tela()

        print("\nPor favor, digite seu Nome e Telefone logo abaixo:")

        nome = input("Nome: ")
        telefone = input("Telefone: ")
        # nome e telefone → variáveis comuns (strings) que recebem o que o usuário digitar
        # As variáveis (nome, telefone) podem mudar de valor conforme o usuário digita algo novo

        contatoExistente = False # "flag" para controlar se achou o contato (Booleana)
        # Quando se diz flag, é só um jeito de falar que essa variável serve como marcador/indicador de alguma condição ou status no código
        # Flags que indicam “algo ainda não aconteceu”, por isso, geralmente, é iniciada como "False"

        for pessoa in contatos:
            if pessoa["Nome"] == nome and pessoa["Telefone"] == telefone:
                contatoExistente = True
                print("\nEsse contato já existe! Não será adicionado.")
                break # Sai do "for", já que encontrou o contato
                # "break" sai imediatamente do loop em que ele está, sem esperar a condição do loop terminar naturalmente
        
        else:
            pessoa = {"Nome": nome, "Telefone": telefone}  # Cria dicionário
            # "Nome" e "Telefone" → chaves fixas do dicionário pessoa.
            # As chaves ("Nome", "Telefone") sempre existem dentro do dicionário, e servem como "rótulos" para armazenar os valores dessas variáveis
            contatos.append(pessoa) # Adiciona o Dicionário criado acima "pessoa" na Lista "contatos"
            print("\nContato adicionado com sucesso!")
        
        input("\nPressione ENTER para voltar ao menu...") # Dar tempo para o usuário ver o que está na tela



    elif escolha == '2': # Listar Contatos --------------------------------------------------------------------------------------------------------------------------------
        limpar_tela()

        print("\nLista de Contatos salvos:")
        # O range() espera um número inteiro (quantidade de repetições)
        # enumerate() usado quando vai percorrer a lista e precisa de índice + valor.
        for i, pessoa in enumerate(contatos, start=1): # start=1 no enumerate() define o valor inicial do contador i para "1". Sem start=1, começa no "0"
            print(f"ID: {i}, {pessoa}")                # Na lista real, o primeiro elemento ainda está no índice 0. start=1 é só para exibir os números na tela

        input("\nPressione ENTER para voltar ao menu...")



    elif escolha == '3': # Editar Contatos --------------------------------------------------------------------------------------------------------------------------------
    # Essa parte do código, fiz para escolher o "Nome" ao invéz de um "ID" para melhorar meu conhecimento sobre "Chaves" nos "Dicionários"
    # Caso tenha dois ou mais nomes iguais, ele sempre vai editar a primeira duplicata da Lista
    # Com o método de "ID", isso não aconteceria
        limpar_tela()

        print("\nDigite o nome do Contato que deseja editar:\n")

        procurarNome = input()

        encontrado = False  

        for pessoa in contatos:
            if procurarNome == pessoa["Nome"]: # ["Nome"] é a chave do dicionário. Usar a chave fixa é mais claro e organizado do que tentar acessar por variável
                                               # Ficaria assim: "if procurarNome == pessoa["0"]". 0 sendo Nome, 1 sendo Telefone. Por Chave é mais intuitivo
                print("\nUsuário encontrado. Digite um novo Nome e Telefone:\n")
                pessoa["Nome"] = input("Novo Nome: ")
                pessoa["Telefone"] = input("Novo Telefone: ")
                print("\nNome e Telefone alterados com sucesso!")
                encontrado = True
                break  

        if not encontrado:  # Se não achou nenhum contato. Essa parte deve ficar fora do Loop para não ficar repetindo o "print" abaixo mesmo dando o resultado certo
        # "if encontrado == False:" é a mesma coisa, porém a opção acima com o "not" é mais “pythônico”. "not" inverte o valor booleano (True → False, False → True)
            print("\nContato inválido. Favor checar a Lista de Contatos novamente.")

        input("\nPressione ENTER para voltar ao menu...")



    elif escolha == '4': # Remover Contatos -------------------------------------------------------------------------------------------------------------------------------
    # Essa parte do código, fiz para escolher um "ID" ao invéz de um "Nome". É uma prática melhor
    # Se houver dois contatos com o mesmo nome, o ID garante que você está removendo o contato certo. IDs são sempre únicos
        limpar_tela()

        print("\nPor favor, digite o ID do contato que deseja remover:\n")

        try: # Feito para tratamento de erros. No caso, usuário NÃO digitar um valor Inteiro
             # Dentro do "Try Catch/Except", fica a lógica normal do que quer que seja feito

            # Novamente, na lista real, o primeiro elemento ainda está no índice 0
            idEscolhido = int(input())
            idEscolhido = idEscolhido - 1 # A razão por subtrair um dígito é que a Lista começa no número 1, graças ao "start=1"
            # Com o "idEscolhido" sendo "0" agora, acessa corretamente o primeiro item.

            if idEscolhido >= 0 and idEscolhido < len(contatos): # len() quando só precisa do tamanho total da lista
                contatos.pop(idEscolhido)
                print("\nContato removido!")
            else:
             print("\nContato inválido. Favor checar a Lista de Contatos novamente.")

        except ValueError: # Essa mensagem só será exibida caso o usuário digite algo que não seja um Int
            print("\nEntrada inválida! Digite um número inteiro correspondente ao ID do contato.")

        input("\nPressione ENTER para voltar ao menu...")



    elif escolha == '5': # Encerrar Programa -------------------------------------------------------------------------------------------------------------------------------
        limpar_tela()

        print("\nSaindo do programa...") # Encerra o .exe. Essa mensagem vai aparecer rápido demais para o usuário ler
        menuRodando = False # Define o menu como falso, assim desligando o programa
        input("\nPressione ENTER para sair...")



    else: # Escolha Inválida ------------------------------------------------------------------------------------------------------------------------------------------------
        limpar_tela()

        print("\nEscolha inválida. Por favor, selecione os números de (1) a (5).")
        input("\nPressione ENTER para voltar ao menu...")