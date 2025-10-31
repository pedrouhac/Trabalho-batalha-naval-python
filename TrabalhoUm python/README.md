# Jogo de Batalha Naval (Python)

Este é um projeto de Batalha Naval simples, jogador contra computador, desenvolvido em Python 3.

## 1. COMO INICIAR E TERMINAR O JOGO

* **Para Iniciar:**
    Basta executar o arquivo Python (ex: `python TrabalhoUm.py`) em um terminal. O jogo começará automaticamente.

* **Para Terminar:**
    O jogo termina sozinho quando um dos participantes (você ou o computador) afunda os 5 navios do oponente. Uma mensagem de vitória ou derrota será exibida, e o programa se encerrará.

## 2. OPÇÕES OFERECIDAS AO USUÁRIO

O jogo funciona em turnos e oferece as seguintes ações:

* **Posicionar Navios:** No início, você deve escolher as posições (linha 0-9 e coluna 0-9) para colocar seus 5 navios. O jogo avisa caso você tente colocar um navio em um lugar já ocupado.

* **Atirar:** No seu turno, você escolhe as coordenadas (linha 0-9 e coluna 0-9) onde quer atirar no tabuleiro inimigo.

* **Tiro Extra:** Se o seu tiro acertar um navio (`X`), você ganha o direito de atirar novamente no mesmo turno.

* **Ver Posições Atacadas:** O jogo sempre mostra seu "tabuleiro de ataque", marcando seus acertos (`X`) e erros (`O`).

* **Ver o Próprio Tabuleiro:** Após o computador jogar, o seu tabuleiro principal é mostrado, para que você veja onde ele atirou (marcando `X` ou `O` nos seus navios ou na água).

* **Comando Especial (Teste):** Durante o seu turno, ao ser perguntado sobre a **LINHA** para atirar, você pode digitar `10`. Isso fará com que o tabuleiro secreto do computador seja exibido, ajudando em testes.

## 3. PRINCIPAIS TELAS DO JOGO

O jogo é jogado inteiramente no terminal e possui três telas principais:

1.  **Tela de Posicionamento:**
    É a primeira tela. Onde você vê seu tabuleiro 10x10 vazio e o jogo pede para você digitar a linha e a coluna para cada um dos seus 5 navios.

2.  **Tela de Ataque (Seu Turno):**
    Esta tela aparece a cada turno seu. Ela mostra o "tabuleiro de ataque" (onde você já atirou no inimigo) e pede as coordenadas do seu próximo tiro.

3.  **Tela de Status (Fim do Turno do PC):**
    Após o computador fazer suas jogadas, esta tela mostra o **seu** tabuleiro principal. Você pode ver onde o computador atirou, se ele acertou (`X`) ou errou (`O`).

4.  **Telas Finais (Vitória/Derrota):**
    Uma mensagem simples que aparece no final do jogo, declarando quem foi o vencedor.

## 4. CONCLUSÃO E LIMITAÇÕES

O jogo cumpre todos os requisitos básicos pedidos: dois tabuleiros 10x10, 5 navios de uma posição cada, turnos alternados, regra do tiro extra e o comando especial de teste.

**Limitações Conhecidas:**

* **"Mira" do Computador:** O computador atira de forma 100% aleatória. Ele não tem "inteligência" para tentar atirar perto de um lugar que ele já acertou.
* **Erro de Digitação:** O programa **NÃO** trata erros se o usuário digitar letras (como 'a', 'b', 'c') em vez de números. Se isso acontecer, o programa irá travar e mostrar um `ValueError`. Não consegui tratar os erros devidamente.
* **Sem Desistência:** Não existe um comando para "desistir" ou "sair" do jogo no meio da partida.