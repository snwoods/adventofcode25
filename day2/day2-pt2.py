# Initial thoughts for part 2:
# Need to also look at all multipliable numbers that will fit? E.g. in 9 there's 1 and 3. 6 there's 1, 2, 3. 10 there's 1, 2, 5. So it's just the factors?
# Also need to account for digit number changing though e.g. 222 and 2222 would need to check 1 and 2 digit lengths. 123456 and 12345678 would need to check 1, 2, 3 and 4?
# So we need the combined set of factors for the start and end of the range. Should be exclusive of the number itself e.g. don't check 2 digits for a 2 digit number
# There would be so many combos to look through though...

id_range_info = []
with open("puzzle-input") as f:
    for val in f.readline().strip().split(','):
        start, end = val.split('-')
        id_range_info.append({"start": start, "end": end})

invalid_ids = []
for id_range in id_range_info:
    print(f"{id_range['start']=}, {id_range['end']=}")
    start_num_digits = len(id_range['start'])
    end_num_digits = len(id_range['end'])
    # There can only be a mirrored number iff there is an even number of digits (assuming 333 not valid)
    valid_num_digits = [x for x in range(start_num_digits, end_num_digits+1) if x % 2 == 0]
    for num_digits in valid_num_digits:
        mirror_portion_length = int(num_digits / 2) # Even, so always a whole number
        print(f"{mirror_portion_length=}")
        # Count backwards from the end number as it could have increased digits (e.g. 95 to 115 should have mirrors from 9 to 11)
        if mirror_portion_length * 2 > start_num_digits:
            # Edit: need to count backwards for start number too as we need extra for the case of 998 to 1012 (mirror length 2 should include 99 to 10)
            # Edit edit: the above almost worked except when the spliced start number had 0 length
            start_mirror_digits = ("0" + id_range['start'])[:mirror_portion_length]
        else:
            start_mirror_digits = id_range['start'][:-mirror_portion_length]
        
        potential_mirrors = [x for x in range(int(start_mirror_digits), int(id_range['end'][:-mirror_portion_length]) + 1)]
        print(potential_mirrors)
        for potensh in potential_mirrors:
            potensh_as_string = str(potensh)
            candidate = int(potensh_as_string + potensh_as_string)
            if candidate >= int(id_range['start']) and candidate <= int(id_range['end']):
                print(f"found: {candidate=}")
                invalid_ids.append(candidate)

# Initial errors: missing 99, 1010 and shouldn't have 565565
# Fixed the false positives by checking the lower bound
print(invalid_ids)
print(f"{sum(invalid_ids)=}")

# The whole "finding the range of potential mirrors" section of lines 18 - 25 is a mess, there must be a better way