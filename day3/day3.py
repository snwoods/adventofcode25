with open("puzzle-input") as f:
    total_joltage = 0
    for line in f:
        left = 0
        right = 0
        print("newline:")
        line = line.strip()
        bank_length = len(line)
        for i, char in enumerate(line):
            digit = int(char)
            if digit > left and (i + 1) < bank_length:
                left = digit
                right = 0
            elif digit > right:
                right = digit
        joltage = int(str(left) + str(right))
        print(f"joltage = {joltage}")
        total_joltage += joltage
    print(f"{total_joltage=}")