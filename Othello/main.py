from board import OthelloBoard
from game_definition import OthelloState, OthelloActionsFunction, OthelloResultFunction, OthelloGame
from agent import Agent, Human, AI

def play(game: OthelloGame, initial_state: OthelloState, agent1: Agent, agent2: Agent):
    current_state = initial_state
    while not game.is_terminal(current_state):
        print(current_state)
        if current_state.player_to_move == agent1.mark:
            action = agent1.make_move(current_state)
        else:
            action = agent2.make_move(current_state)
        current_state = game.result_function.result(current_state, action)
    print(current_state)
    if current_state.state.check_winner() != '-':
        winner = agent1 if current_state.state.check_winner() == agent1.mark else agent2
        print(f"Pobednik je {winner}!")
    else:
        print("Nerešeno je")

if __name__ == "__main__":
    board = OthelloBoard()
    initial_state = OthelloState(board, 'X')
    actions_function = OthelloActionsFunction()
    result_function = OthelloResultFunction()
    game = OthelloGame(actions_function, result_function, max_player=False, alpha_beta=True, max_depth=3)
    agent1 = Human(game, 'X', "Čovek")
    agent2 = AI(game, 'O', "AI")
    
    play(game, initial_state, agent1, agent2)