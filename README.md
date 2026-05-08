# Projeto: Implementação do Algoritmo Minimax para Pac-Man

## Integrantes do Grupo
* Enzo Gazolla Nagano - RA: 22401710
* Rodrigo Silva Madeira Campos - RA: 22400645
* Pedro Cezar Pires Henriques - RA: 22400985

## Resumo da Implementação

A solução para o exercício consistiu em implementar o algoritmo Minimax na classe `MinimaxAgent`, localizada no arquivo `seuPacManAgents.py`. 

A lógica principal foi construída utilizando a função recursiva `minimax`, que prevê as jogadas futuras simulando os turnos do Pac-Man e dos fantasmas através dos seguintes passos:

1. **Condição de Parada**: A recursão para e retorna a avaliação estática (`self.evaluationFunction`) se o jogo terminar em vitória/derrota ou atingir a profundidade limite (`self.depth`).

2. **Turnos e Profundidade**: O turno alterna entre o Pac-Man (índice 0) e os fantasmas (índice > 0). A profundidade da árvore só é incrementada após o turno do último fantasma.

3. **Maximização (Pac-Man)**: O Pac-Man testa todas as opções para encontrar o caminho com a maior pontuação. Na raiz, ele retorna a ação escolhida; nas camadas internas, retorna o valor máximo.

4. **Minimização (Fantasmas)**: Os fantasmas testam as suas opções e selecionam o cenário com a menor pontuação. Esse valor mínimo é repassado para atrapalhar a estimativa do Pac-Man.