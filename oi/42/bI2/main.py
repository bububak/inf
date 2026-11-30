# with open("01.txt") as f:
#     n = int(f.readline().strip())
#     heights = list(map(int, f.readline().strip().split()))

n = int(input())
h = [0] + list(map(int, input().strip().split())) + [0]


puddles = 1
for depth in range(1, n + 1):
    # puddles = 0
    true_is_peak_false_is_valley = None
    for i in range(1, len(h) - 1):
        # if heights[i - 1] <= depth and heights[i] > depth:
        # puddles += 1

        if h[i] == depth:
            if h[i - 1] > h[i]:
                true_is_peak_false_is_valley = True
            elif h[i - 1] < h[i]:
                true_is_peak_false_is_valley = False
            if h[i + 1] > h[i] and true_is_peak_false_is_valley:
                puddles += 1
                true_is_peak_false_is_valley = None
            if h[i + 1] < h[i] and not true_is_peak_false_is_valley:
                puddles -= 1
                true_is_peak_false_is_valley = None

    print(puddles)
