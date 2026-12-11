from common import read_input


def get_squares(forest):
    squares = 0

    for i in range(len(forest)):
        for j in range(len(forest[0])):
            for k in range(1, len(forest) - i):
                if j+k < len(forest):
                    if all(item=='#' for item in (forest[i][j], forest[i+k][j], forest[i][j+k], forest[i+k][j+k])):
                        squares += 1

    return squares






def test_get_squares():
    assert get_squares(["#...#", ".....", ".....", ".....", "#...#"]) == 1
    assert get_squares([".#..#", ".....", ".....", ".#..#", "....."]) == 1
    assert get_squares([".....", ".....", ".##..", ".##..", "....."]) == 1
    assert get_squares(["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]) == 1
    assert get_squares(["#..#", ".##.", ".##.", "#..#"]) == 2
    assert get_squares(["#...#", ".....", "..#.#", ".....", "#.#.#"]) == 2
    assert get_squares([".##..", ".##.#", ".....", "#.##.", "..##."]) == 2
    assert get_squares(["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]) == 5


forest = read_input(3)

print(get_squares(forest))
