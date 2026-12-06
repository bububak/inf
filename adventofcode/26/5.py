def do_operation(op, n="0"):
    for c in op:
        backup = n
        match c:
            case "1":  # bksp
                n = n[:-1]
                if len(n) == 0:
                    n = "0"
            case "2":  # 0 -> 3
                for i in range(len(n)):
                    if n[i] == "0":
                        n = n[0:i] + "3" + n[i + 1 :]
            case "3":  # *6
                n = str(int(n) * 6)
            case "4":  # 7
                if n == "0":
                    n = "7"
                else:
                    n += "7"
            case "5":  # oct
                n = oct(int(n))[2:]
            case "6":  # *8
                n = str(int(n) * 8)
            case "7":  # 1
                if n == "0":
                    n = "1"
                else:
                    n += "1"
            case "8":  # 1 -> 9
                for i in range(len(n)):
                    if n[i] == "1":
                        n = n[0:i] + "9" + n[i + 1 :]
            case "9":  # /2
                n = str(int(n) // 2)

        if len(n) > 4:
            n = backup
    return n


numbers = set()
for a in range(1,10):
    numbers.add(do_operation(f"{a}"))
    for b in range(1,10):
        numbers.add(do_operation(f"{a}{b}"))
        for c in range(1,10):
            numbers.add(do_operation(f"{a}{b}{c}"))
final = 0
for number in numbers:
    final += int(number)
print(final)


numbers = set()
final = 0
queue = ["0"]
while len(queue) != 0:
    a = queue.pop()
    for i in range(1, 10):
        b = do_operation(str(i), n=str(a))
        if not b in numbers:
            queue.append(b)
            numbers.add(b)
            final += int(b)
print(final)
