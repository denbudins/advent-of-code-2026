with open("task-4.txt", "r") as inputFile:
    barcodes = inputFile.read().splitlines()

minNumberOfInstruction = []

for barcode in barcodes:
    for length in range(1, len(barcode) + 1):
        positions = {}

        for index, character in enumerate(barcode):
            if character == "?":
                continue

            position = index % length

            if position in positions and positions[position] != character:
                break

            positions[position] = character
        else:
            minNumberOfInstruction.append(length)
            break

barcodeWitoutWhitespace  = "".join(barcodes)

for length1 in range(1, len(barcodeWitoutWhitespace) + 1):
    positions = {}

    for index, character in enumerate(barcodeWitoutWhitespace):
        if character == "?":
            continue

        position = index % length1

        if position in positions and positions[position] != character:
            break

        positions[position] = character
    else:
        print('Task 2: ',length1)
        break

print('Task 1: ',sum(minNumberOfInstruction))