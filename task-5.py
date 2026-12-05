def press_button(number, button):
    if button == "oct":
        return int(oct(number)[2:])

    if button == "bksp":
        return number // 10

    if button.startswith("*"):
        return number * int(button[1:])

    if button.startswith("/"):
        return number // int(button[1:])

    if "->" in button:
        a, b = button.split("->")
        return int(str(number).replace(a, b))

    return int(str(number) + button)

with open("task-5.txt", "r") as inputFile:
    availableButtons = [
        button.strip("[]")
        for button in inputFile.read().split()
    ]

reachable = {0}

for _ in range(3):
    reachable = reachable | {
        press_button(number, button)
        for number in reachable
        for button in availableButtons
    }

print(sum(reachable))

reachable = {0}
current = {0}

while current:
    new_numbers = set()

    for number in current:
        for button in availableButtons:
            result = press_button(number, button)

            if result <= 9999 and result not in reachable:
                new_numbers.add(result)

    reachable.update(new_numbers)
    current = new_numbers

print(sum(reachable))