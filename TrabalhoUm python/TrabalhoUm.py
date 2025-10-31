from random import randint #Importanto o randint para posteriormente aleatorizar a escolha de posições do computador


#Constantes do jogo
AGUA = '~'  # Símbolo para água
NAVIO = 'N' # Símbolo para navio
ACERTO = 'X' # Símbolo para acerto
ERRO = 'O'   # Símbolo para tiro na água


#Funções principais
def criar_tabuleiro(): #Cria o tabuleiro (lista de listas) 10x10 "vazio"
    tabuleiro = []
    for _ in range(10): #Placeholder, porque não estamos utilizando aquela variável, só me importa que irão ocorrer 5 vezes
        linha = [] #Cria uma linha vazia
        for _ in range(10):
            linha.append(AGUA) #Adiciona 10x o símbolo de água na linha
        tabuleiro.append(linha) #Adiciona a linha ao tabuleiro
    return tabuleiro

def mostrar_tabuleiro(tabuleiro): #Mostra o tabuleiro no terminal
    # mprime os números das colunas (0 a 9)
    print('   ', end='') #'end='' impede de pular linha
    for i in range(10):
        print(f' {i} ', end='')
    print() #Pula a linha
    
    #Imprime o número da linha (0 a 9) e a linha
    for i in range(10):
        print(f' {i} ', end='') #Número da linha
        for j in range(10):
            print(f' {tabuleiro[i][j]} ', end='') #Posição no tabuleiro
        print() #Pula a linha no final da linha

def posicionar_navios_jogador(tabuleiro_jogador): #Jogador escolhe onde quer seus navios
    cont=0
    print('=' * 30)
    while cont < 5: #Enquanto o jogador não tiver escolhido 5 posições VÁLIDAS não sai do loop
        while True:
            linha=int(input(f'Digite a LINHA que você quer posicionar o seu {cont+1} navio[0-9]: '))
            coluna=int(input(f'Digite a COLUNA que você quer posicionar o seu {cont+1} navio[0-9]: '))
            if linha >= 0 and linha <= 9 and coluna >= 0 and coluna <= 9: #Conferindo se os valores digitadas então dentro do tamanho do tabuleiro 
                break
        if tabuleiro_jogador[linha][coluna]==AGUA:  #Confere se a posição desejada para o navio está ocupada ou não
            tabuleiro_jogador[linha][coluna]=NAVIO  #Se não ocupada, essa posição recebe um navio
            cont+=1
        else:
            print('Posição ocupada, escolha outra!')
        
def posicionar_navios_computador(tabuleiro_computador): #Computador escolher onde quer seus navios
    cont=0
    while cont < 5: #Enquanto o computador não tiver escolhido 5 posições diferentes não sai do loop
        linha=randint(0,9) #Por meio do randint importado no inicio, gera posições aleatórias dos navios
        coluna=randint(0,9)  

        if tabuleiro_computador[linha][coluna]==AGUA: #Confere se a posição desejada para o navio está ocupada ou não
            tabuleiro_computador[linha][coluna]=NAVIO #Se não ocupada, essa posição recebe um navio 
            cont+=1
        

def jogador_atira(tabuleiro_computador, tabuleiro_ataque_jogador): #Função para o tiro do jogador
    print('=' * 30)
    print('Vez do jogador atirar!')
    
    while True: 
        while True: #Garante que os valores digitados sejam válidos, ficando dentro de um loop infinito até digitar coretamente
            linha_tiro=int(input('Digite a LINHA que você quer dar o tiro[0-9][OU 10 PARA VER O TABULEIRO DO COMPUTADOR]: ')) 
            if linha_tiro == 10: #Comando especial para visualizar o tabuleiro do computador, para testes
                print('=' * 30)
                print('Mostrando o tabuleiro do computador:')
                mostrar_tabuleiro(tabuleiro_computador) 
                continue
            coluna_tiro=int(input('Digite a COLUNA que você quer dar o tiro:'))
            if linha_tiro >= 0 and linha_tiro <= 9 and coluna_tiro >= 0 and coluna_tiro <= 9: #Confere se os valores são válidos
                    break
        if tabuleiro_ataque_jogador[linha_tiro][coluna_tiro]==ACERTO or tabuleiro_ataque_jogador[linha_tiro][coluna_tiro]==ERRO: #Impede que o jogador atire em locais repetidos
            print('CUIDADO! Você ja atirou nessa posição anteriormente!\nDigite outra posição!')
            continue #Se já tiver atirado nessa posição retorna ao inicio do while para pedir outra posição   

        if tabuleiro_computador[linha_tiro][coluna_tiro]==NAVIO: #Confere se tem um navio no tabuleiro do comutador na posição digitada pelo jogador
            print('Você acertou um navio inimigo! Parabéns!')
            tabuleiro_ataque_jogador[linha_tiro][coluna_tiro]=ACERTO
            print('Como você acertou, você tem direito a outro tiro! Boa sorte!')
            return True #Retorna true or false para contabilizar quantos acertos(tiros certos) foram geitos pelo jogador até o momento
        elif tabuleiro_computador[linha_tiro][coluna_tiro]==AGUA:
            print('Você acertou na água! Tente novamente na próxima!')
            tabuleiro_ataque_jogador[linha_tiro][coluna_tiro]=ERRO
            return False #Ao retornar false não há o incremento na variável de acertos do jogador        
        
def computador_atira(tabuleiro_jogador, tabuleiro_ataque_computador): #Função para o tiro do computador
    print('=' * 30)
    print('Vez do computador atirar!')

    while True:
        linha_tiro=randint(0,9) #Utiliza o randint para aleatorizar uma posição do tabuleiro para atirar
        coluna_tiro=randint(0,9)

        if tabuleiro_ataque_computador[linha_tiro][coluna_tiro]==ACERTO or tabuleiro_ataque_computador[linha_tiro][coluna_tiro]==ERRO:
            continue #Retorna para o início do while caso a posição atual ja tenha sido "atirada", gerando uma posição diferente
        
        if tabuleiro_jogador[linha_tiro][coluna_tiro]==NAVIO: #Analisa se a posição tem um navio no tabuleiro do jogador
            print(f'O computador acertou o seu navio na posição [{linha_tiro}, {coluna_tiro}]\nEle tem direito a mais um tiro ')
            tabuleiro_ataque_computador[linha_tiro][coluna_tiro]=ACERTO #Atualiza o tabuleiro de ataque do computador com o 'X'
            tabuleiro_jogador[linha_tiro][coluna_tiro]=ACERTO #Atualiza o tabuleiro do jogador com o 'X', para melhor visualização da situação
            return True
        elif tabuleiro_jogador[linha_tiro][coluna_tiro]==AGUA: #Caso o computador tenha errado o tiro é realizado a mesma lógica do if de cima, mas aficionando a 'O' no lugar do tiro, o símbolo de erro
            print(f'O computador atirou na posição [{linha_tiro}, {coluna_tiro}] e não acertou nenhum navio')
            tabuleiro_ataque_computador[linha_tiro][coluna_tiro]=ERRO
            tabuleiro_jogador[linha_tiro][coluna_tiro]=ERRO
            return False          



#Criando os tabuleiros para iniciar o jogo
tabuleiro_jogador = criar_tabuleiro() 
tabuleiro_computador = criar_tabuleiro() 
tabuleiro_ataque_jogador = criar_tabuleiro() 
tabuleiro_ataque_computador = criar_tabuleiro() 

print('=' * 30)
print('     BATALHA NAVAL')
print('=' * 30)

#Chamando as funções de posicionamento dos navios
posicionar_navios_jogador(tabuleiro_jogador) 
posicionar_navios_computador(tabuleiro_computador)

#Declarando variáveis para contabilizar os acertos do jogador e do computador
acertos_jogador = 0
acertos_computador = 0

while True: #Loop principal do jogo (cada volta é um turno completo)
    
    #Vez do jogador
    print('\n')
    print('=' * 30)
    print('     TURNO DO JOGADOR')
    
    print('\nEste é o seu tabuleiro de ataque:')
    mostrar_tabuleiro(tabuleiro_ataque_jogador)
    
    acertou = True #Começa True para dar a primeira chance
    while acertou: #Loop para o "tiro extra" 
        
        #Chamando a função de tiro que retorna True (se acertou) ou False (se errou)
        acertou = jogador_atira(tabuleiro_computador, tabuleiro_ataque_jogador)
        
        #Se acertou, contabiliza um acerto
        if acertou:
            acertos_jogador += 1 
        
        #Confere se é vitória do jogador 
        if acertos_jogador == 5:
            break #Quebra o loop do "tiro extra"
        
    if acertos_jogador == 5:
        print('\n')
        print('=' * 30)
        print('   PARABÉNS! VOCÊ VENCEU!')
        print('   Você afundou todos os 5 navios!')
        print('=' * 30)
        mostrar_tabuleiro(tabuleiro_ataque_jogador)
        break #Termina o jogo (sai do loop principal)

    #Vez do computador
    print('\n')
    print('=' * 30)
    print('     TURNO DO COMPUTADOR')
    
    acertou = True #Começa True para dar a primeira chance
    while acertou: #Loop para o "tiro extra" 
        
        acertou = computador_atira(tabuleiro_jogador, tabuleiro_ataque_computador)
        
        if acertou:
            acertos_computador += 1
            
        #Confere se é vitória do computador 
        if acertos_computador == 5:
            break
    
    if acertos_computador == 5:
        print('\n')
        print('=' * 30)
        print('   O COMPUTADOR VENCEU!')
        print('   Ele afundou todos os seus 5 navios!')
        print('=' * 30)
        break #Termina o jogo
        
    print('\n--- Situação do seu tabuleiro: ---')
    mostrar_tabuleiro(tabuleiro_jogador)
    print('---------------------------------')