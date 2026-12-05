"""
https://adventofcode.com/2026/day/4
"""

COLORS = "roygbv"

# at this point i should build this separately and just import it
def read_file(filename: str):
    
    # for this case I think I prefer a list tbh
    res = []

    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            res.append(line)

    return res


def main():
    file = input("plz hand the input route: ")
    inputed = read_file(file)

    print(inputed)



main()
