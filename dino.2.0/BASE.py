while True:

    try:
        number = int(input("Enter a number: "))
        result = 100 / number

    except ValueError:
        print("That's not a valid number!")
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

    else:
        print(f"The result of 100 / by {number} is: {result}")
        if number < 0:
            print("Negative number.")
        if number > 0:
            print("Positive number.")

    finally:
        print("Execution completed.")

    break
