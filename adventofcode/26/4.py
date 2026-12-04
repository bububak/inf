with open("4.txt") as f:
    cumulative = 0
    l = f.readline().strip()
    while l != "":
        not_found = True
        l = l.strip("?")
        print(l)
        if len(l) == 0:
            not_found = False
            print("?", "1")
            cumulative += 1
        i = 1
        while not_found and i <= len(l):  # block size
            barcode = list(l)
            continue_scan_for_this_block_size = True
            for j in range(len(l)):  # go by each letter
                c = l[j]
                # print(c)
                if c != "?" and continue_scan_for_this_block_size:
                    # print(c)
                    offset = j % i
                    for k in range(len(l) // i):
                        if barcode[k * i + offset] == "?" or barcode[k * i + offset] == c:
                            barcode[k * i + offset] = c
                        else:
                            continue_scan_for_this_block_size = False
                            # print(f"failed on inserting {c} into slot {k*i+offset}, occupied by {barcode[k*i+offset]} - size {i}")
                            break
            if continue_scan_for_this_block_size:
                not_found = False
                cumulative += i
                print(l, i)
                break
            elif i == len(l) -1:
                not_found = False
                cumulative += i + 1
                print(l, i+1)
                break
            continue_scan_for_this_block_size = True
            i += 1

        l = f.readline().strip()

print(cumulative)
