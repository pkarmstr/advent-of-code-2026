from typing import List, Dict, Tuple
from collections import defaultdict

def matrix_str_to_lists(raw_matrix: str) -> List[List[str]]:
    return [list(row) for row in raw_matrix.split('\n')]

def matrix_to_sparse(matrix: List[List[str]]) -> Dict[int, List[int]]:
    sparse_mat = defaultdict(list)
    for i, row in enumerate(matrix):
        for j, cell in enumerate(row):
            if cell == '#':
                sparse_mat[i].append(j)
    return sparse_mat


def count_squares(raw_matrix: str) -> int:
    matrix = matrix_str_to_lists(raw_matrix)
    sparse_mat = matrix_to_sparse(matrix)
    num_rows = len(matrix)
    total_squares = 0
    # we don't care about cells in the bottom row
    # skip them in iteration
    for i in range(num_rows-1):
        row = sparse_mat[i]
        if len(row) < 2:
            # 0 or 1 pound in the row, can't form a square
            continue
        # we don't care about cells in the last column
        for j in range(len(row)-1):
            pound = row[j]
            for k in range(j+1, len(row)):
                next_pound = row[k]
                distance = next_pound - pound
                bottom_row = sparse_mat[i+distance]
                #print(f'pound={pound},next_pound={next_pound}, bottom_row={bottom_row}')
                if pound in bottom_row and next_pound in bottom_row:
                    total_squares += 1

    return total_squares

def find_next_valid_pound(
        pound_idx: Tuple[int, int],
        sparse_mat: Dict[int, List[int]],
        mat_dim: Tuple[int, int]) -> List[Tuple[int, int]]:
    candidates = []
    x,y = pound_idx
    for row_idx in range(x+1, mat_dim[0]):
        row = sparse_mat[row_idx]
        if len(row) == 0:
            continue
        #print(f'maybe row? {row}')
        for cell in row:
            if cell <= y:
                continue
            candidates.append((row_idx, cell))
    return candidates

def verify_candidate(
        a: Tuple[int, int],
        b: Tuple[int, int], 
        sparse_mat: Dict[int, List[int]],
        mat_dim: Tuple[int, int]) -> bool:
    diff_x = b[0] - a[0]
    diff_y = b[1] - a[1]
    #print(f'diff = {diff_x}, {diff_y}')
    third_corner = (a[0] + diff_y, a[1] - diff_x)
    #print(f'third corner = {third_corner}')
    if not exists_in_matrix(third_corner, sparse_mat, mat_dim):
        return False
    fourth_corner = (b[0] + diff_y, b[1] - diff_x)
    #print(f'fourth corner = {fourth_corner}')
    if not exists_in_matrix(fourth_corner, sparse_mat, mat_dim):
        return False
    #print('successful candidate!')
    return True

def exists_in_matrix(
        point: Tuple[int, int], 
        sparse_mat: Dict[int, List[int]], 
        mat_dim: Tuple[int, int]) -> bool:
    if point[0] >= mat_dim[0]:
        return False
    if point[1] >= mat_dim[1]:
        return False
    row = sparse_mat[point[0]]
    if len(row) == 0:
        return False
    return point[1] in row


def count_all_squares(raw_matrix: str) -> int:
    matrix = matrix_str_to_lists(raw_matrix)
    sparse_mat = matrix_to_sparse(matrix)
    num_rows = len(matrix)
    if len(matrix) < 2:
        return 0
    num_cols = len(matrix[0])
    total_squares = count_squares(raw_matrix)
    for i in range(num_rows-1):
        row = sparse_mat[i]
        if len(row) == 0:
            # no pound signs in this row
            continue
        for j in row:
            if j == (num_cols - 1):
                # if we are in the last column, there's nowhere to search
                break
            # look for pound signs that are to the right and down
            candidates = find_next_valid_pound((i, j), sparse_mat, (num_rows, num_cols))
            #print(f'original={i}, {j}')
            #print(f'candidates={candidates}')
            for c in candidates:
                if verify_candidate((i,j), c, sparse_mat, (num_rows, num_cols)):
                    total_squares += 1
    return total_squares


def main():
    test_cases1 = [
            ('#...#\n.....\n.....\n.....\n#...#', 1),
            ('.#..#\n.....\n.....\n.#..#\n.....', 1),
            ('.....\n.....\n.##..\n.##..\n.....', 1),
            ('#..#\n.##.\n.##.\n#..#', 2),
            ('#...#\n.....\n..#.#\n.....\n#.#.#', 2),
            ('#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#', 2),
            ('.##..\n.##.#\n.....\n#.##.\n..##.', 2),
            ('#.#.#\n.....\n#.#.#\n.....\n#.#.#', 5),
            ('#####\n#####\n#####\n#####\n#####', 30)
        ]
    for input_, expected in test_cases1:
        actual = count_squares(input_)
        print(f'input:\n{input_}\nexpected={expected}, actual={actual}\n')

    with open('input1.txt', 'r') as f:
        part1_input = f.read()

    part1_solution = count_squares(part1_input)
    print(f'part1: {part1_solution}')

    test_cases2 = [
            ('.#...\n....#\n.....\n#....\n...#.', 1),
            ('..#..\n.....\n#...#\n.....\n..#..', 1),
            ('....#..\n.......\n#......\n.......\n......#\n.......\n..#....', 1),
            ('#.###\n.##.#\n##.##\n.#.#.\n.##.#', 5),
            ('#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#', 6),
            ('..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..', 6),
            ('#######\n#######\n#######\n#######\n#######\n#######\n#######', 196)
        ]

    for input_, expected in test_cases2:
        actual = count_all_squares(input_)
        print(f'input:\n{input_}\nexpected={expected}, actual={actual}\n')

    part2_solution = count_all_squares(part1_input)
    print(f'part2: {part2_solution}')

if __name__ == '__main__':
    main()
