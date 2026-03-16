from typing import List
from board import OthelloBoard

class OthelloState:
    def __init__(self, state: OthelloBoard, player_to_move: str):
        self.state = state
        self.player_to_move = player_to_move

    def __str__(self) -> str:
        return f"{self.state}\nIgrač na potezu: {self.player_to_move}"

class OthelloAction:
    def __init__(self, row, column, mark):
        self.row = row
        self.column = column
        self.mark = mark

    def __str__(self):
        return f"Postavi znak {self.mark} u polje {self.row}, {self.column}"

class OthelloActionsFunction:
    @staticmethod
    def actions(game_state: OthelloState) -> List[OthelloAction]:
        actions_list = []
        for row in range(game_state.state.board_size[0]):
            for column in range(game_state.state.board_size[1]):
                if check_availability(row, column, game_state):
                    actions_list.append(OthelloAction(row, column, game_state.player_to_move))

        return actions_list

class OthelloResultFunction:
    @staticmethod
    def result(game_state: OthelloState, action: OthelloAction) -> OthelloState:
        if action is None:
            new_player_to_move = 'X' if game_state.player_to_move == 'O' else 'O'
            return OthelloState(game_state.state, new_player_to_move)
        new_state = game_state.state.clone()
        new_state.set_value(action.row, action.column, action.mark)
        flip(action.row, action.column, game_state.player_to_move, new_state)
        new_player_to_move = 'X' if action.mark == 'O' else 'O'
        return OthelloState(new_state, new_player_to_move)

class OthelloGame:
    def __init__(self, actions_function: OthelloActionsFunction, result_function: OthelloResultFunction,
                 max_player: bool = True, alpha_beta: bool = False, max_depth: int = None) -> None:
        self.actions_function = actions_function
        self.result_function = result_function
        self.max_player = max_player
        self.alpha_beta = alpha_beta
        self.max_depth = max_depth

    def compute_utility(self, game_state: OthelloState) -> float:
        opponent = 'O' if game_state.player_to_move == 'X' else 'X'

        my_discs = sum(row.count(game_state.player_to_move) for row in game_state.state.board)
        opp_discs = sum(row.count(opponent) for row in game_state.state.board)
        disc_diff = my_discs - opp_discs

        my_moves = len(self.actions_function.actions(game_state))
        opp_moves = len(self.actions_function.actions(OthelloState(game_state.state, opponent)))
        mobility = my_moves - opp_moves

        corners = [(0, 0), (0, 7), (7, 0), (7, 7)]
        my_corners = sum(1 for r, c in corners if game_state.state.get_value(r, c) == game_state.player_to_move)
        opp_corners = sum(1 for r, c in corners if game_state.state.get_value(r, c) == opponent)
        corner_value = my_corners - opp_corners

        edges = [(0, i) for i in range(8)] + [(7, i) for i in range(8)] + [(i, 0) for i in range(8)] + [(i, 7) for i in range(8)]
        my_edges = sum(1 for r, c in edges if game_state.state.get_value(r,c) == game_state.player_to_move)
        opp_edges = sum(1 for r, c in edges if game_state.state.get_value(r,c) == opponent)
        edge_value = my_edges - opp_edges

        score = 10 * disc_diff + 5 * mobility + 25 * corner_value + edge_value
        return score

    def is_terminal(self, game_state: OthelloState) -> bool:
        if not game_state.state.is_full():
            return (len(self.actions_function.actions(OthelloState(game_state.state, "X"))) == 0
                    and len(self.actions_function.actions(OthelloState(game_state.state, "O"))) == 0)
        return True

    def minimax_decision(self, state: OthelloState) -> OthelloAction | None:
        if len(self.actions_function.actions(state)) == 0:
            return None

        best_action = None
        best_value = float("-inf")
        if self.alpha_beta:
            alpha = float("-inf")
            beta = float("inf")
        else:
            alpha = None
            beta = None
        depth = 0
        for action in self.actions_function.actions(state):
            value = self.__min_value(self.result_function.result(state, action), alpha, beta, depth + 1)
            if value > best_value:
                best_value = value
                best_action = action
            if self.alpha_beta:
                if value > alpha:
                    alpha = value

        print(f"AI je postavio na: {best_action.row},{best_action.column}")
        return best_action

    def __max_value(self, state: OthelloState, alpha: float = None, beta: float = None, depth: int = None) -> float:
        if self.is_terminal(state) or ((self.max_depth is not None) and (depth == self.max_depth)):
            if self.max_player:
                return self.compute_utility(state)
            return -self.compute_utility(state)
        max_value = float("-inf")
        for action in self.actions_function.actions(state):
            value = self.__min_value(self.result_function.result(state, action), alpha, beta, depth + 1)
            if value > max_value:
                max_value = value
            if self.alpha_beta:
                if value > alpha:
                    alpha = value
                if alpha >= beta:
                    break
        return max_value

    def __min_value(self, state: OthelloState, alpha: float = None, beta: float = None, depth: int = None) -> float:
        if self.is_terminal(state) or ((self.max_depth is not None) and (depth == self.max_depth)):
            if self.max_player:
                return self.compute_utility(state)
            return -self.compute_utility(state)
        min_value = float("inf")
        for action in self.actions_function.actions(state):
            value = self.__max_value(self.result_function.result(state, action), alpha, beta, depth + 1)
            if value < min_value:
                min_value = value
            if self.alpha_beta:
                if value < beta:
                    beta = value
                if alpha >= beta:
                    break
        return min_value

def check_availability(row, column, game_state: OthelloState) -> bool:
    if game_state.state.get_value(row, column) != ' ':
        return False
    dir_step = [-1, 0, 1]
    opponent = 'X' if game_state.player_to_move == 'O' else 'O'
    for row_step in dir_step:
        for column_step in dir_step:
            if row_step == 0 and column_step == 0:
                continue
            r = row + row_step
            c = column + column_step
            if out_of_range(r, c, game_state.state) or game_state.state.get_value(r, c) != opponent:
                continue
            while not out_of_range(r, c, game_state.state) and game_state.state.get_value(r, c) == opponent:
                r += row_step
                c += column_step
            if not out_of_range(r, c, game_state.state) and game_state.state.get_value(r, c) == game_state.player_to_move:
                return True

    return False

def flip(row, column, player_to_move, game_state: OthelloBoard):
    dir_step = [-1, 0, 1]
    opponent = 'X' if player_to_move == 'O' else 'O'
    for row_step in dir_step:
        for column_step in dir_step:
            if row_step == 0 and column_step == 0:
                continue
            r = row + row_step
            c = column + column_step
            if out_of_range(r, c, game_state) or game_state.get_value(r, c) != opponent:
                continue
            while not out_of_range(r, c, game_state) and game_state.get_value(r, c) == opponent:
                r += row_step
                c += column_step
            if not out_of_range(r, c, game_state) and game_state.get_value(r, c) == player_to_move:
                r -= row_step
                c -= column_step
                while game_state.get_value(r, c) == opponent:
                    game_state.set_value(r, c, player_to_move)
                    r -= row_step
                    c -= column_step

def out_of_range(row, column, game_state: OthelloBoard):
    if row == game_state.board_size[0] or column == game_state.board_size[1] or row == -1 or column == -1:
        return True
    return False
