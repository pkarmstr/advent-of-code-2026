from collections import Counter

LIGHTS = dict((v,i) for i,v in enumerate("roygbv"))

def calculate_distance(program: str) -> int:
    current = "r"
    distance = 0
    i = 0
    while i < len(program):
        next_ = program[i]
        distance += distance_to_next(current, next_)
        #print(f'curr_distance={distance}')
        current = next_
        i += 1
    return distance

def distance_to_next(current: str, next_: str) -> int:
    if current == next_:
        return len(LIGHTS)
    curr_idx = LIGHTS[current]
    next_idx = LIGHTS[next_]
    if curr_idx < next_idx:
        return next_idx - curr_idx
    dist_to_end = len(LIGHTS) - curr_idx
    return dist_to_end + next_idx

def maximize_distance(program: str) -> str:
    # FURTHEREST_ORDER = "rvbgyo"
    counts = Counter(program)
    output = ('r' * counts['r']) + \
            ('v' * counts['v']) + \
            ('b' * counts['b']) + \
            ('g' * counts['g']) + \
            ('y' * counts['y']) + \
            ('o' * counts['o'])
    return output

def main():
    test_cases = [
            ('r', 6),
            ('o', 1),
            ('v', 5),
            ('or', 6),
            ('obbvb', 16),
            ('roygbv', 11),
            ('vbgyor', 30),
            ('vvvvvv', 35)
        ]
    for program, expected_distance in test_cases:
        actual = calculate_distance(program)
        print(f'program="{program}", expected={expected_distance}, actual={actual}')

    with open('./input.txt', 'r') as f:
        main_program = f.readline().strip()

    part1 = calculate_distance(main_program)
    print(f'distance of part 1 = {part1}')

    test_cases2 = [
            ("rybryb", "rrbbyy"),
            ("vrvbvg", "rvvvbg")
        ]
    for program, expected_max in test_cases2:
        actual = maximize_distance(program)
        print(f'program={program}, expected={expected_max}, actual={actual}')
    
    part2 = calculate_distance(maximize_distance(main_program))
    print(f'distance of part 2 = {part2}')

if __name__ == '__main__':
    main()
