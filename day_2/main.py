"""
https://adventofcode.com/2026/day/2
"""

steps = "roygbv"

def read_file(filename: str):
    
    res = ""

    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            res += line

    return res


def dictify_string(response: str):
    res = {}
    for i in response:
        if i not in res:
            res[i] = 1
        else:
            res[i] += 1

    return res

def reorganizer(value: dict):
    """
    roygbv
    """

    res =  ''

    starter = value.get('r', 0)
    if starter > 0:
        res += 'r'*starter
        value['r'] = 0

    for i in reversed(steps):
        data = value.get(i, 0)
        if data > 0:
            res += i * data

    return res

def calculator(trace: str):
    # our steps
    counter = 0
    index = 0
    
    for j in trace: 
        timestamp = counter
        while True:

            if steps[index % len(steps)] == j:
                if counter - timestamp == 0:
                    # this means we must have given a complete loop, so actually +6
                    counter += 6
                # print(f"Se pasaron {counter - timestamp}, estamos en el paso {j}")
                break
            else:
                # print(f"entramos al else: steps - {steps[index % len(steps)]} - counter: {counter}")
                index += 1
                counter += 1

            if counter - timestamp >= len(steps):
                # print(f"'{j}' no encontrado en steps, se restan 6")
                counter -= 6
                break 
    return counter


def main():

    # first our string
    filename = input("Plz hand in the input route: ")
    res = read_file(filename)

    print(f"Day 2 step 1: {calculator(res)}")

    # Now day 2 alg

    dictified = dictify_string(res)
    reorganized = reorganizer(dictified)
    print(f"Day 2 step 2: {calculator(reorganized)}")


main()
