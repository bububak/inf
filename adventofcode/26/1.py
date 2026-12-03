id_counts = {}
with open("1.txt") as f:
    l = f.readline().strip()
    while l != "":
        print(l)
        id_counts[l] = id_counts.get(l, 0) + 1
        l = f.readline().strip()

a = sorted(id_counts.items(), key=lambda item: item[1])

print(a)
