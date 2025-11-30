common_list = []
for digit_one in range(0,10):
    for digit_two in range(0,10):
        for digit_three in range(0,10):
            for digit_four in range(0,10):
                all = (digit_one**4) + (digit_two**4) + (digit_three**4) + (digit_four**4)
                if str(all) == str(digit_one) + str(digit_two) + str(digit_three) + str(digit_four):
                    
                    common_list.append(all)

print(common_list)
    