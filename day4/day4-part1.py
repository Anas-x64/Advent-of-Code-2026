with open('input.txt') as f:
    barcodes = f.read().splitlines()

total = 0

for barcode in barcodes:
    if barcode == "":
        continue

    length = len(barcode)

    for k in range(1, length + 1):
        valid = True

        for i in range(k):
            colors_seen = set()
            for j in range(i, length, k):
                if barcode[j] != "?":
                    colors_seen.add(barcode[j])

            if len(colors_seen) > 1:
                valid = False
                break

        if valid:
            total += k
            break

print(total)
