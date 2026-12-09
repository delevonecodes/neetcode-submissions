class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        grids = [[set(),set(),set()],[set(),set(),set()],[set(),set(),set()]]
        columns = [set() for _ in range(9)]
        for i, row in enumerate(board):
            grid = i // 3            
            seen = set()
            for j, column in enumerate(row):
                if not column.isdigit():
                    continue
                if column in seen:
                    return False
                if column in columns[j]:
                    return False
                if column in grids[grid][j//3]:
                    return False
                grids[grid][j//3].add(column)
                seen.add(column)
                columns[j].add(column)
        
        return True