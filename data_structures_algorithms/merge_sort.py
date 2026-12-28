#merge and sort
def merge_sort_number(array):
    if len(array) <= 1:
        return array
    mid = len(array) // 2
    left_part = merge_sort_number(array[:mid])
    right_part = merge_sort_number(array[mid:])
    sorted_num = []
    i = 0
    j = 0

    while i < len(left_part) and j < len(right_part):
        if left_part[i] < right_part[j]:
            sorted_num.append(left_part[i])
            i += 1
        else:
            sorted_num.append(right_part[j])
            j += 1
    sorted_num.extend(left_part[i:])
    sorted_num.extend(right_part[j:])

    return sorted_num

if __name__ == "__main__":
    unsorted_list = []
    while True:
        user = input("Enter number disorderly(q to quit): ").lower().strip()
        if user == "q":
            break
        else:
            unsorted_list.append(int(user))
    print("unsorted list:", unsorted_list)
    print("Sorted list:", merge_sort_number(unsorted_list))
