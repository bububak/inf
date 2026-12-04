field = []
with open("3.txt") as f:
    l = f.readline().strip()
    while l != "":
        field.append(l)
        l = f.readline().strip()

final_count = 0
for y in range(len(field)-1):
    for x in range(len(field[0])-1):
        # now we are going through all locations, so we find all squares for that location in bottom right
        # print("main:",y, x)
        for i in range(1,min(len(field)-y,len(field[0])-x)):
            for j in range(i): # j je extra y offset a i-j je xovy offset
                if  field[y][x+j] == "#" and field[y+j][x+i] == "#" and field[y+i][x+i-j] == "#" and field[y+i-j][x] == "#":
                    # print("found:", y, x, y+i, x+i)
                    final_count += 1
print(final_count)
