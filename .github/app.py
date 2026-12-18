def main():
    # 1. Sum a list of numbers using the built-in sum() function
    numbers = [10, 20, 30, 40, 50]
    total = sum(numbers)
    print(f"Sum of list: {total}")  # Output: 150

    # 2. Sum with a starting offset value
    total_with_offset = sum(numbers, 100)
    print(f"Sum with start=100: {total_with_offset}")  # Output: 250

    # 3. Sum numbers entered by the user
    user_input = input("Enter numbers separated by spaces: ")
    if user_input.strip():
        user_numbers = [float(x) for x in user_input.split()]
        print(f"Sum of user input: {sum(user_numbers)}")

    # 4. Sum numbers from a text file (one number per line)
    # Create a sample file first for demonstration
    with open("numbers.txt", "w") as f:
        f.write("12.5\n7.5\ninvalid_line\n30\n")

    file_total = 0.0
    with open("numbers.txt", "r") as f:
        for line in f:
            try:
                file_total += float(line.strip())
            except ValueError:
                pass  # Skip lines that aren't valid numbers
    print(f"Sum from file: {file_total}")  # Output: 50.0


if __name__ == "__main__":
    main()
