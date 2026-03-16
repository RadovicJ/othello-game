from typing import List, Tuple

class OthelloBoard:
    def __init__(self, board_size: Tuple[int, int] = (8, 8), board: List[List[str]] = None) -> None:
        self.board_size = board_size
        self.board = board if board is not None else self.__create_board()

    def __create_board(self) -> List[List[str]]:
        board = [[" " for _ in range(self.board_size[1])] for _ in range(self.board_size[0])]
        board[3][3], board[4][4] = "X", "X"
        board[3][4], board[4][3] = "O", "O"
        return board
    
    def clone(self) -> "OthelloBoard":
        return OthelloBoard(self.board_size, [row[:] for row in self.board])
    
    def get_value(self, row: int, column: int) -> str:
        return self.board[row][column]
    
    def set_value(self, row: int, column: int, mark: str) -> None:
        self.board[row][column] = mark
    
    def check_winner(self) -> str:
        count_x = 0
        count_o = 0
        for row in range(self.board_size[0]):
            for column in range(self.board_size[1]):
                if self.board[row][column] == "X":
                    count_x += 1
                else:
                    count_o += 1

        if count_x > count_o: return 'X'
        if count_x < count_o: return 'O'
        return '-'
    
    def is_full(self) -> bool:
        return all([value != " " for row in self.board for value in row])
    
    def __str__(self) -> str:
        draw = ""
        for i in range(self.board_size[0]):
            draw += "|"
            for j in range(self.board_size[1]):
                draw += self.board[i][j] + "|"
            draw += "\n"
        return draw[:-1]
        