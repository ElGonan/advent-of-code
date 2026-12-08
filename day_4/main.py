"""
https://adventofcode.com/2026/day/4
"""

# at this point i should build this separately and just import it
def read_file(filename: str):
    
    # for this case I think I prefer a list tbh
    res = []

    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            res.append(line)

    return res

def read_file_stripped(filename: str):
    
    res = ''

    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            res += line.strip('\n')
            
    return res



def get_matching(line: str, array_len: int):
    dictionary = {}

    for i in range(len(line)):

        if line[i] == "?":
            continue

        if i % array_len not in dictionary:
            dictionary[i % array_len] = line[i]
        else:
            if  line[i] != dictionary[i % array_len]: # I check if my stored color matches what Im seeing
                return False

    return True

def calculate_color(line: str):

    for length in range(1, len(line) + 1):
        val = get_matching(line, length)
        if val:
            return length

    return False


def main():
    file = input("plz hand the input route: ")
    inputed = read_file(file)

    counter = 0
    for line in inputed:
       counter += calculate_color(line)

    print(f"The value of day 4, part one is: {counter}")

    # first time day 2 will actually change sum on the reading part

    print(f"The value fo day 4 part two is: {calculate_color(read_file_stripped(file))}")




main()
