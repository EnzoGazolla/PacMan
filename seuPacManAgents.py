# multiAgents.py
# --------------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
#
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


from util import manhattanDistance
from game import Directions
import random, util

from game import Agent
from pacman import GameState
from multiAgents import MultiAgentSearchAgent


class MinimaxAgent(MultiAgentSearchAgent):
    def getAction(self, gameState: GameState):
        """Enzo Gazolla Nagano, RA:22401710
           Rodrigo Silva Madeira Campos, RA: 22400645
           Pedro Cezar Pires Henriques, RA: 22400985
        """

        def minimax(agentIndex=0, depth=0, state=gameState):
            # Condição de Parada: se o jogo acabou (vitória ou derrota) ou se chegamos na profundidade máxima
            if state.isWin() or state.isLose() or depth == self.depth:
                # Retorna a pontuação atual do estado usando a função de avaliação
                return self.evaluationFunction(state)

            # Calcula quem é o próximo a jogar
            # Se o agente atual for o último fantasma, o próximo será o Pac-Man (0)
            if agentIndex == state.getNumAgents() - 1:
                nextAgentIndex = 0
                nextDepth = depth + 1  # A profundidade só aumenta quando é a vez do Pac-Man de novo
            else:
                nextAgentIndex = agentIndex + 1  # Passa para o próximo fantasma
                nextDepth = depth  # A profundidade continua a mesma na rodada dos fantasmas

            # Turno do Pac-Man (Maximização)
            if agentIndex == 0:
                maxValue = -float('inf')  # Começa com o menor valor possível
                bestAction = None

                # Para cada ação possível que o Pac-Man pode tomar
                for action in state.getLegalActions(agentIndex):
                    # Gera o que aconteceria no jogo se tomasse essa ação
                    nextState = state.generateSuccessor(agentIndex, action)
                    
                    # Calcula o score dessa ação chamando o minimax para o próximo estado
                    score = minimax(nextAgentIndex, nextDepth, nextState)
                    
                    # Se o score for maior que o nosso maior valor até agora, atualizamos
                    if score > maxValue:
                        maxValue = score
                        bestAction = action
                
                # Se for a primeira chamada (raiz), precisamos retornar a melhor ação
                if depth == 0 and agentIndex == 0:
                    return bestAction
                # Nas outras chamadas recursivas, retornamos apenas o valor numérico
                return maxValue

            # Turno dos Fantasmas (Minimização)
            else:
                minValue = float('inf')  # Começa com o maior valor possível

                # Para cada ação possível que o fantasma pode tomar
                for action in state.getLegalActions(agentIndex):
                    # Gera o que aconteceria no jogo se tomasse essa ação
                    nextState = state.generateSuccessor(agentIndex, action)
                    
                    # Calcula o score dessa ação chamando o minimax para o próximo estado
                    score = minimax(nextAgentIndex, nextDepth, nextState)
                    
                    # Se o score for menor que o nosso menor valor até agora, atualizamos
                    if score < minValue:
                        minValue = score
                
                # Os fantasmas só precisam passar o menor valor possível para cima (para o Pac-Man)
                return minValue

        # Inicia a recursão e retorna a melhor ação calculada
        return minimax()



def betterEvaluationFunction(currentGameState: GameState):
    pos = currentGameState.getPacmanPosition()
    food = currentGameState.getFood().asList()
    ghostStates = currentGameState.getGhostStates()

    # Calcula a distância de Manhattan para a comida mais próxima
    foodDistances = [manhattanDistance(pos, f) for f in food]
    if len(foodDistances) > 0:
        minFoodDistance = min(foodDistances)
    else:
        minFoodDistance = 0

    # Distância para o fantasma mais próximo
    ghostDistances = [manhattanDistance(pos, ghost.getPosition()) for ghost in ghostStates]
    minGhostDistance = min(ghostDistances)

    # Aumenta a pontuação se o fantasma estiver assustado, mas penaliza se estiver muito perto
    scaredTimes = [ghostState.scaredTimer for ghostState in ghostStates]
    if min(scaredTimes) > 0:
        minGhostDistance = 0  # Ignora fantasmas assustados

    return currentGameState.getScore() - (1.5 / (minFoodDistance + 1)) + (2 / (minGhostDistance + 1))

# Abbreviation
better = betterEvaluationFunction
