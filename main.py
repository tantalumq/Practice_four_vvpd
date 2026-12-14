import numpy as np


def creating_array():
    while True:
        choice_len = input(
            "Choose an option:\n1 - Enter size of the array\n2 - Go back to main menu\n"
        )
        if choice_len == "1":
            length_rows = int(input("Enter the vertical size of your array\n"))
            length_cols = int(input("Enter the horizontal size of your array\n"))
            if length_rows <= 0 or length_cols <= 0:
                raise ValueError
        elif choice_len == "2":
            return None
        else:
            raise ValueError

        way_of_creating = input(
            "Choose a way to create an array:\n"
            "1 - Manually\n"
            "2 - Automatically (filling with random numbers from 0 to 100)\n"
            "3 - Go back\n"
        )

        if way_of_creating == "1":
            array = np.zeros((length_rows, length_cols), dtype="int64")
            for i in range(length_rows):
                for j in range(length_cols):
                    print(f"Row {i + 1}; Col {j + 1}")
                    array[i, j] = int(input("Enter your element:\n"))
            return array

        elif way_of_creating == "2":
            array = np.random.randint(0, 101, (length_rows, length_cols))
            return array

        elif way_of_creating == "3":
            continue

        else:
            raise ValueError


def functions(array):
    choose = input(
        "Choose an option:\n"
        "a) Calculate the sum of each row and column of array\n"
        "b) Print main and secondary diagonals of array-matrix\n"
        "c) Count number of positive elements above main diagonal\n"
        "d) Find a row with maximum value of mean\n"
        "e) Calculate the sum of positive elements for rows without zeros\n"
        "f) Go back to main menu\n"
    )
    if choose == "a":
        func_a(array)

    elif choose == "b":
        func_b(array)

    elif choose == "c":
        func_c(array)

    elif choose == "d":
        func_d(array)

    elif choose == "e":
        func_e(array)

    elif choose == "f":
        pass

    else:
        raise ValueError


def func_a(matrix: np.ndarray):
    sum_rows = matrix.sum(axis=1)
    sum_cols = matrix.sum(axis=0)

    print("Sum for rows:")
    for i in range(matrix.shape[0]):
        print(f"Row {i + 1}: {sum_rows[i]}")

    print("Sum for columns:")
    for j in range(matrix.shape[1]):
        print(f"Column {j + 1}: {sum_cols[j]}")


def func_b(matrix: np.ndarray):
    print("Main diagonal:", matrix.diagonal(), sep="\n")
    print("Secondary diagonal", matrix.T[::-1].diagonal(), sep="\n")


def func_c(matrix: np.ndarray):
    triang = np.triu(matrix, 1).flatten()
    print("The amount of positive elements above main diagonal:")
    print(triang[triang > 0].size)


def func_d(matrix: np.ndarray):
    means_rows = matrix.mean(axis=1)
    print("Rows with maximum mean:")
    print(*(np.where(means_rows == means_rows.max())[0] + 1), sep=", ")
    print("mean =", means_rows.max())


def func_e(matrix: np.ndarray):
    flag = True
    for i in range(matrix.shape[0]):
        row = matrix[i]
        if np.all(row != 0):
            print(f"Sum for row {i + 1}: {row[row > 0].sum()}")
            flag = False
    if flag:
        print("Every row contains a zero!")


print("Welcome to my program!!!")
arr = np.array([])

while True:
    try:
        choice = input(
            "Choose an option:\n"
            "1 - Create a new array\n"
            "2 - Show array\n"
            "3 - Do some stuff with array\n"
            "4 - Quit program\n"
        )

        if choice == "1":
            new_arr = creating_array()
            if new_arr is not None:
                arr = new_arr
        elif choice == "2":
            if arr.size == 0:
                print("Your array is empty!\n" + "You need to create it first!")
            else:
                print(arr)

        elif choice == "3":
            if arr.size == 0:
                print("Your array is empty!\n" + "You need to create it first!")
            else:
                functions(arr)

        elif choice == "4":
            break

        else:
            raise ValueError

    except (ValueError, OverflowError):
        print("Wrong input!\nTry again!")
    except (KeyboardInterrupt, EOFError):
        break
