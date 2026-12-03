import re
import numpy as np


def part1(is_tree: np.ndarray[tuple[int,int], np.dtype[np.bool]], 
          nb_lines: int, len_lines: int) -> None:
    max_len = min(nb_lines, len_lines)
    
    nb_squares = 0

    for k in range(1, max_len):
        for i in range(nb_lines-k):
            for j in range(len_lines-k):
                if np.all( is_tree[[i, i, i+k, i+k], 
                                        [j, j+k, j, j+k]] ):
                    nb_squares += 1

    print(nb_squares)


def part2(tree_positions: list[tuple[int, int]]) -> None:
    nb_squares = 0

    list_of_squares = []

    for pos1 in tree_positions:
        for pos2 in tree_positions:
            if pos1 == pos2: continue

            d1 = pos2[0]-pos1[0]
            d2 = pos2[1]-pos1[1]

            pos3 = (pos1[0] - d2, pos1[1] + d1)
            pos4 = (pos2[0] - d2, pos2[1] + d1)

            if pos3 not in tree_positions or pos4 not in tree_positions: continue

            square = sorted( [pos1, pos2, pos3, pos4] )

            if square in list_of_squares: continue

            list_of_squares.append(square)
            nb_squares += 1

    print(nb_squares)



if __name__ == "__main__":
    with open("day3/input.txt") as f:
        lines = f.readlines()

    lines = [line.strip() for line in lines]

    tree_positions = [
        [
            match.start() 
            for match in re.finditer('#', line)
        ]
        for line in lines
    ]

    nb_lines  = len(lines)
    len_lines = len(lines[0])

    is_tree = np.zeros( (nb_lines, len_lines), dtype=bool )
    for i, tree_pos in enumerate(tree_positions):
        is_tree[i, tree_pos] = True

    part1(is_tree, nb_lines, len_lines)

    tree_pos = []
    for i, positions in enumerate(tree_positions):
        for pos in positions:
            tree_pos.append((i, pos))

    part2(tree_pos)

    
