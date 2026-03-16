from abc import abstractmethod, ABC

from game_definition import OthelloState, OthelloAction, check_availability, OthelloGame

class Agent(ABC):
    def __init__(self, game: OthelloGame, mark, name):
        self.game = game
        self.mark = mark
        self.name = name

    @abstractmethod
    def make_move(self, game_state: OthelloState) -> OthelloAction | None:
        pass

    def __str__(self) -> str:
        return self.name

class Human(Agent):
    def __init__(self, game, mark, name):
        super().__init__(game, mark, name)

    def make_move(self, game_state: OthelloState) -> OthelloAction | None:
        available_cells = self.game.actions_function.actions(game_state)
        if len(available_cells) == 0: return None
        for cell in available_cells:
            print(f"{cell.row},{cell.column}", end=" | ")
        while True:
            print(f"\nUnesite red: ")
            row = int(input())
            print(f"Unesite kolonu: ")
            column = int(input())
            if check_availability(row, column, game_state):
                return OthelloAction(row, column, self.mark)
            print("Nevalidno polje")

class AI(Agent):
    def __init__(self, game, mark, name):
        super().__init__(game, mark, name)

    def make_move(self, game_state: OthelloState) -> OthelloAction | None:
        return self.game.minimax_decision(game_state)
