def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    salaries.sort()
    mid_val = 0
    median_val = 0
    list_len = len(salaries)
    print(list_len)
    if list_len % 2 == 0:
        mid_val = int(list_len / 2)
        median_val = (salaries[mid_val] + salaries[mid_val-1])/2
        return median_val
    if list_len % 2 == 1:
        mid_val = int((list_len- 1) / 2)
        median_val = salaries[mid_val]
        return median_val

    pass
