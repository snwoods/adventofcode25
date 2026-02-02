def add_dummy_border(roll_line):
    return "." + roll_line + "."

with open("puzzle-input") as f:
    line1 = f.readline().strip()
    line1 = add_dummy_border(line1)
    row_length = len(line1)
    blank_line = "." * row_length
    paper_matrix = [blank_line, line1]
    col_length = 3
    for line in f:
        paper_matrix.append(add_dummy_border(line.strip()))
        col_length += 1
    paper_matrix.append(blank_line)

accessible_rolls = 0
# updated_rolls = paper_matrix.copy()
for i, row in enumerate(paper_matrix):
    if i == 0 or i == col_length - 1:
        continue
    for j, col in enumerate(row):
        paper_neighbours = 0
        if j == 0 or j == row_length - 1:
            continue
        if paper_matrix[i][j] != '@':
            continue
        # print(f"{i=} {j=}")
        for a in range(-1, 2):
            for b in range(-1, 2):
                if a == b == 0:
                    continue
                if paper_matrix[i+a][j+b] == '@':
                    paper_neighbours += 1
        if paper_neighbours < 4:
            accessible_rolls += 1
            # temp = list(updated_rolls[i])
            # temp[j] = 'x'
            # updated_rolls[i] = "".join(temp)
print(accessible_rolls)
# for row in updated_rolls:
#     print(row)
# for row in paper_matrix:
#     print(row)