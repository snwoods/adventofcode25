NUM_BATTERIES = 12
with open("puzzle-input") as f:
    total_joltage = 0
    for line in f:
        voltage_digits = [0] * NUM_BATTERIES
        print("newline:")
        line = line.strip()
        bank_length = len(line)
        for i, char in enumerate(line):
            digit = int(char)
            for j in range(0, NUM_BATTERIES):
                # The further the battery is, the later it can be found in the bank
                #print(f"in j, {i=} {j=}, {voltage_digits[j]=} {digit=}")
                if digit > voltage_digits[j] and (NUM_BATTERIES + i - j) <= bank_length:
                    voltage_digits[j] = digit
                    # If we find a better number, reset all the smaller columns to start refilling them
                    for x in range(j+1, NUM_BATTERIES):
                        voltage_digits[x] = 0
                    break
        #print(voltage_digits)
        # can probs be rewritten with a lambda?
        acc = ""
        for x in voltage_digits:
            acc += str(x)
        joltage = int(acc)
        print(f"joltage = {joltage}")
        total_joltage += joltage
    print(f"{total_joltage=}")

# 