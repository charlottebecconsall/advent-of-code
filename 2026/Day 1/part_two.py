def parse_input(input_path):
    result = []
    input = open(input_path, "r")
    for line in input:
        result.append(int(line))
    return result

def get_counts(input: list):
    counts = {}
    for num in input:
        if num in counts.keys():
            counts[num] += 1
        else:
            counts[num] = 1
    return counts

def find_top_three(counts: dict):
    top_three = []
    counts_list = list(counts.values())
    counts_list.sort()

    for count in counts_list:
        for input_num in counts.keys():
            if counts[input_num] == count and len(top_three) < 3 and input_num not in top_three:
                top_three.append(input_num)

    return top_three

def get_result(top_three):
    result = 1
    for num in top_three:
        result *= num
    return result
    

def main():
    input = parse_input("2026\\Day 1\\input.txt")
    counts = get_counts(input)
    top_three = find_top_three(counts)
    result = get_result(top_three)
    print(result)


main()