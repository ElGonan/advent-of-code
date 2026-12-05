"""
https://adventofcode.com/2026/day/3
"""

# for this specific case, read file will be modified to save the length and height

def read_file(filename: str):
    
    res = []
    width = 0
    height = 0

    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            res.append(line)
            if width == 0:
                width = len(line)
            height += 1


    return res, width, height


def get_squares(tiles: list, width: int, height: int):

    """
    SOL: per each tile, make a dict or sum of all the trees, that way I can 
    know my x distances, which can be translated to my y distances. If those
    distances have an #, it means it is a square. So I can add +1
    """
    squares = 0

    for x in range(len(tiles)):
        x_trees = []
        for y in range(len(tiles[x])):
            if tiles[x][y] == "#":
                x_trees.append([x, y])

        if len(x_trees) == 0:
            continue

        # Now, once we save all the #, we can check if the distances in Y are also #
        for coord_x in range(len(x_trees)):
            for coord_x2 in range(coord_x + 1, len(x_trees)):
                # check if it's on range
                s = (x_trees[coord_x2][1] - x_trees[coord_x][1])

                # now with s we check
                c = x_trees[coord_x][0] + s
                d = x_trees[coord_x2][0] + s

                if c > height - 1 or d > height - 1:
                    continue
                else:
                    if tiles[c][x_trees[coord_x][1]] == "#" and  tiles[d][x_trees[coord_x2][1]] == "#":
                        squares += 1

    return squares

def get_moved_squares(tiles: list, width: int, height: int):
    """
    SOL: per each tile, make a dict or sum of all the trees, that way I can 
    know my x distances, which can be translated to my y distances. If those
    distances have an #, it means it is a square. So I can add +1

    But now since we also consider rotated squares, the rule of thumb is:

    getting 2 points, let's say, 1,1 and 4,5, we just need to do the math:
    4 - 1: 3
    5 - 1: 4

    Therefore our a is 3 and our b is 4

    and on each step: (a,b) -> (b, -a)
    
    so the next step must be:

    (3, 4) -> (4, -3)

    (4,5) + (4, -3) = (8, 2)

    One more time:
    (4, -3) -> (-3, -4)
    (8, 2) + (-3, -4) = (5, -2)

    Now, if we do it one more time, we must reach our starting point:
    (-3, -4) -> (-4, 3)
    (5, -2) + (-4, 3) = (1,1)

    The loop is complete. Therefore, It is correct
    """
    squares = 0

    x_trees = []
    for x in range(len(tiles)):
        for y in range(len(tiles[x])):
            if tiles[x][y] == "#":
                x_trees.append([x, y])

        if len(x_trees) == 0:
            continue


    # Now, once we save all the #, we can check if the distances in Y are also #
    for coord_x in range(len(x_trees)):
        for coord_x2 in range(coord_x + 1, len(x_trees)):

            # Now we also compare with the new rule!
            starting_point = x_trees[coord_x2]
            a = x_trees[coord_x2][0] - x_trees[coord_x][0]
            b = x_trees[coord_x2][1] - x_trees[coord_x][1]

            first_point_x = starting_point[0] + b
            first_point_y = starting_point[1] - a

            if 0 <= first_point_y < width and 0 <= first_point_x < height:

                if tiles[first_point_x][first_point_y] == "#":

                    # flip
                    a1 = b
                    b1 = -a

                    second_point_x = first_point_x + b1
                    second_point_y = first_point_y - a1

                    if 0 <= second_point_y < width and 0 <= second_point_x < height:
                        if tiles[second_point_x][second_point_y] == "#":
                            # jackpot!

                            squares += 1


    """
    Our checking of the next 2 squares will always cause that, if we check, let's say
    (0, 4)
    (2, 3)

    We will find the other 2 points that create the square
    (2, -1)
    2,3 -> 1, 1    (-1, -2)
    1, 1 -> -1, 2  (-2, 1)

    So, when we reach (1,1) and (-1, 2), we will do the same, which will give us
    the original (0, 4) and (2, 3) and will count as a new square, which it isn't.

    So we just need to /2 the response

    """
    return int(squares / 2)


def main():
    file = input("plz hand the input route: ")
    res, width, height = read_file(file)

    print(f"Part one: {get_squares(res, width, height)}")
    print(f"Part two: {get_moved_squares(res, width, height)}")

main()
