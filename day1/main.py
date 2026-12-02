from collections import Counter

def main():
    ids = []
    with open('./input.txt', 'r') as f:
        for line in f:
            cleaned = line.strip()
            if cleaned == '':
                continue
            ids.append(int(cleaned))
    print(f'length of all ids is {len(ids)}')
    counts = Counter(ids)
    top_three = counts.most_common(3)
    print(f'top 3: {top_three}')
    result = top_three[0][0] * top_three[1][0] * top_three[2][0]
    print(f'result for part 1: {result}')
    bottom_three = counts.most_common()[-3:]
    print(f'bottom 3: {bottom_three}')
    result_2 = bottom_three[0][0] * bottom_three[1][0] * bottom_three[2][0]
    print(f'result for part 2: {result_2}')

if __name__ == '__main__':
    main()
