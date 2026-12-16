with open('input.txt') as f:
    text = f.read()

buttons = [button.strip("[]") for button in text.split()]

reachable = {0}
current = {0}

for step in range(3):
    next_values = set()

    for value in current:
        for button in buttons:
            if button == "oct":
                new_value = int(format(value, 'o'))
            elif button == "bksp":
                new_value = value // 10
            elif button.startswith("*"):
                new_value = value * int(button[1:])
            elif button.startswith("/"):
                new_value = value // int(button[1:])
            elif "->" in button:
                old, new = button.split("->")
                new_value = int(str(value).replace(old, new))
            else:
                new_value = int(str(value) + button)

            next_values.add(new_value)

    reachable |= next_values
    current = next_values

print(sum(reachable))
