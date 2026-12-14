def create_input_data(day_num, real_data = False):

    if real_data:
        with open(f"real_inputs/day_{str(day_num).zfill(2)}.txt", "r") as file:
            input_data = [line.strip("\n") for line in file.readlines()]
    else:
        with open(f"test_inputs/day_{str(day_num).zfill(2)}.txt", "r") as file:
            input_data = [line.strip("\n") for line in file.readlines()]
    
    return input_data