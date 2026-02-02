num_dial_positions = 100
start_num = 50

def turn_dial(curr_pos: int, incr: bool, num_turns: int):
    actual_turns = num_turns % 100
    if incr:
        raw_incr = curr_pos + actual_turns
        if raw_incr >= num_dial_positions:
            return raw_incr - num_dial_positions
        else:
            return raw_incr
    else:
        raw_decr = curr_pos - actual_turns
        if raw_decr < 0:
            return num_dial_positions + raw_decr
        else:
            return raw_decr
        
# new_pos = turn_dial(start_num, True, 5)
# print(new_pos)
# new_pos = turn_dial(new_pos, True, 5)
# print(new_pos)
# new_pos = turn_dial(new_pos, True, 5)
# print(new_pos)
# new_pos = turn_dial(new_pos, True, 5)
# print(new_pos)
# new_pos = turn_dial(new_pos, True, 30)
# print(new_pos)
# new_pos = turn_dial(new_pos, True, 30)
# print(new_pos)
# new_pos = turn_dial(new_pos, False, 33)
# print(new_pos)

turn_info = []
with open("day1-input") as f:
    for line in f:
        a = line.strip()
        turn_info.append({"incr": a[0] == "R", "num_turns": int(a[1:])})
curr_num = start_num
zeroes_counted = 0
for ti in turn_info:
    curr_num = turn_dial(curr_num, ti['incr'], ti['num_turns'])
    if curr_num == 0:
        zeroes_counted += 1
print(zeroes_counted)