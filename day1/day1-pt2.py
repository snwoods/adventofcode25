import math

num_dial_positions = 100
start_num = 50
zeroes_counted = 0

def incr_zeroes(incr, debug=""):
    global zeroes_counted
    zeroes_counted += incr
    print(f"{debug}: zeroes_counted = {zeroes_counted}")
    return zeroes_counted

def turn_dial(curr_pos: int, incr: bool, num_turns: int):
    actual_turns = num_turns % 100
    full_rotations = math.floor(num_turns / 100)
    if full_rotations > 0:
        incr_zeroes(full_rotations, num_turns)
    if incr:
        raw_incr = curr_pos + actual_turns
        if raw_incr > num_dial_positions:
            incr_zeroes(1, num_turns)
            return raw_incr - num_dial_positions
        elif raw_incr == num_dial_positions:
            incr_zeroes(1, num_turns)
            return 0
        else:
            return raw_incr
    else:
        raw_decr = curr_pos - actual_turns
        if raw_decr < 0:
            if curr_pos != 0: # Initially I missed this edge case, if it's already on 0, crossing the bounday shouldn't increase the 0s
                incr_zeroes(1, num_turns)
            return num_dial_positions + raw_decr
        elif raw_decr == 0:
            incr_zeroes(1, num_turns)
            return 0
        else:
            return raw_decr

turn_info = []
with open("day1-input") as f:
    for line in f:
        a = line.strip()
        turn_info.append({"incr": a[0] == "R", "num_turns": int(a[1:]), "raw": a})
curr_num = start_num
print("------------------")
for ti in turn_info:
    curr_num = turn_dial(curr_num, ti['incr'], ti['num_turns'])
    print(f"{ti['raw']} => {curr_num}")
    print("------------------")
print(zeroes_counted)