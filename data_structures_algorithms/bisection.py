#bi-secton search
def square_root_bisection(number, tolerance=0.01, max_num_of_itr=50):
    low = 0
    high = max(1, number)
    if number < 0:
        raise ValueError("Square root of negative number is not defined in real numbers")
    if number == 0 or number == 1:
        print(f"The square root of {number} is {number}")
        return number
    for i in range(max_num_of_itr):
        mid = (low + high) / 2
        mid_square = mid * mid
        mid_difference = high - low

        if mid_square == number or mid_difference <= tolerance:
            print(f"The square root of {number} is approximately {mid}")
            return mid

        elif mid_square > number:
            high = mid

        else:
            low = mid
    print(f"Failed to converge within {max_num_of_itr} iterations")
    return None

if __name__ == "__main__":
    user = int(input("Square root of :"))
    print(square_root_bisection(user))

#print(square_root_bisection(4))
