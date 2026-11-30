# with open("01.txt") as f:
#     n = int(f.readline().strip())
#     heights = list(map(int, f.readline().strip().split()))

n = int(input())
heights = [0] + list(map(int, input().strip().split())) + [0]


for depth in range(1, n + 1):
    puddles = 0
    for i in range(1, len(heights) - 1):

        if heights[i - 1] <= depth and heights[i] > depth:
            puddles += 1

    print(puddles)
