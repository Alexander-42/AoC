BASE_SEQ = "roygbv"

START_POS = 0

def part_one_ans(input):
    curr = START_POS
    base_seq_pos = START_POS
    for c in input:
        next_base_seq_pos = -1
        if c == "r":
            next_base_seq_pos = 0
        if c == "o":
            next_base_seq_pos = 1
        if c == "y":
            next_base_seq_pos = 2
        if c == "g":
            next_base_seq_pos = 3
        if c == "b":
            next_base_seq_pos = 4
        if c == "v":
            next_base_seq_pos = 5

        offset = next_base_seq_pos - base_seq_pos
        if offset <= 0:
            offset += 6
        curr += offset
        base_seq_pos = next_base_seq_pos
    return curr

def part_two_ans(input):
    counts = {key: 0 for key in BASE_SEQ}
    for c in input:
        counts[c] = counts.get(c, 0) + 1

    rearranged = "r"*counts["r"]
    for key in BASE_SEQ[1:][::-1]:
        rearranged += key*counts.get(key, 0)

    return part_one_ans(rearranged)
    

if __name__ == "__main__":
    with open("input.txt", "r") as file:
        input = file.readline()
        print(part_one_ans(input))
        print(part_two_ans(input))
    file.close()