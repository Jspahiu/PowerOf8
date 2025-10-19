def power_of_8(number):
    count = 0

    # if (number & (~(number & (number - 1)))):
    if number > 0 and (number & (number - 1)) == 0:
        while number > 1:
            number >>= 1
            count += 1

        if (count % 3 == 0):
            return True
        else:
            return False

number = int(input("Enter your number: "))
if power_of_8(number):
    print(f"Yes, {number} is the power of 8.")
else:
    print(f"No, {number} is not the power of 8.")