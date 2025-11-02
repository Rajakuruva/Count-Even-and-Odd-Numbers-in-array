# Count Even and Odd Numbers in an Array
def count_even_and_odd_numbers(array):
    if len(array)==0:
        return 0, 0
    e_count = 0
    o_count = 0
    for num in array:
        if num%2==0:
            e_count+=1
        else:
            o_count+=1
    return e_count, o_count


array_data1 = [1, 2, 3, 4, 5, 6]
even_arr_1, odd_arr_1 = count_even_and_odd_numbers(array_data1)

array_data2 = []
even_arr_2, odd_arr_2 = count_even_and_odd_numbers(array_data2)

array_data3 = [-1, -2, -3, -4, -5, -6]
even_arr_3, odd_arr_3 = count_even_and_odd_numbers(array_data3)

array_data4 = [-1, 2, -3, -4, 5, 6]
even_arr_4, odd_arr_4 = count_even_and_odd_numbers(array_data4)

array_data5 = [0, 0, 0, 0]
even_arr_5, odd_arr_5 = count_even_and_odd_numbers(array_data5)

array_data6 = [0, -1, 2, 3, 0, -4, 6]
even_arr_6, odd_arr_6 = count_even_and_odd_numbers(array_data6)

array_data7 = [2, 2, 2, 2, 2, 2]
even_arr_7, odd_arr_7 = count_even_and_odd_numbers(array_data7)


array_data8 = [3, 3, 3, 3, 3, 3]
even_arr_8, odd_arr_8 = count_even_and_odd_numbers(array_data8)

print(f"Case1: Even count {even_arr_1} and Odd count {odd_arr_1}")
print(f"Case2: Even count {even_arr_2} and Odd count {odd_arr_2}")
print(f"Case3: Even count {even_arr_3} and Odd count {odd_arr_3}")
print(f"Case4: Even count {even_arr_4} and Odd count {odd_arr_4}")
print(f"Case5: Even count {even_arr_5} and Odd count {odd_arr_5}")
print(f"Case6: Even count {even_arr_6} and Odd count {odd_arr_6}")
print(f"Case7: Even count {even_arr_7} and Odd count {odd_arr_7}")
print(f"Case8: Even count {even_arr_8} and Odd count {odd_arr_8}")

# Time Complexity: O(n)
# Space Complexity: O(1)