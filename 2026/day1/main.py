

def parse_input( input ):
    counts = {}
    for line in input:
        line = line.strip()
        counts[line] = counts.get(line, 0) + 1
    return counts
def parse_input_str( input ): 
    counts = {}
    for line in input.split("\n"):
        line = line.strip()
        counts[line] = counts.get(line, 0) + 1
    return counts
def find_most_ids( input, test=False ):

    counts = parse_input_str(input) if test else parse_input(input)
    sorted_most_common_ids = sorted(counts, key=lambda k: counts[k], reverse=True)
    return sorted_most_common_ids[0:3]

def find_least_ids( input, test=False ):

    counts = parse_input_str(input) if test else parse_input(input)
    sorted_least_common_ids = sorted(counts, key=lambda k: counts[k])
    return sorted_least_common_ids[0:3]

def ans_part_one( input, test=False):
    f, s, t = find_most_ids(input, test)
    f, s, t = int(f), int(s), int(t)
    return f*s*t

def ans_part_two( input, test=False ):
    f, s, t = find_least_ids(input, test)
    f, s, t = int(f), int(s), int(t)
    return f*s*t

if __name__ == "__main__":
    test_input = "57\n57\n55\n57\n76\n78\n57\n45\n43\n78\n43\n76\n43\n78\n57\n45\n57\n76\n43\n43\n76"
    with open("input.txt", "r") as input:
        print(ans_part_two(input))
    input.close()
    #print(ans_part_one(test_input, test=True))
 
