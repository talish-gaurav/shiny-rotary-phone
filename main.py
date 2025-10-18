tot = int(input("Enter your total amount : "))

list_of_notes = [1000, 500, 100, 50, 20, 10, 5, 2, 1]

for i in list_of_notes:
    number_of_notes = tot // i
    tot %= i
    if number_of_notes != 0:
        print(f"The number of notes of {i} is {number_of_notes}" )