def compare_and_swap(a: int, b: int):
    if a > b:
        a, b = b, a

    return a, b


def sort_3_numbers(a: int, b: int, c: int):
    a, b = compare_and_swap(a, b)
    b, c = compare_and_swap(b, c)
    a, b = compare_and_swap(a, b)

    return a, b, c


def read_input(input_str):
    a, b, c = list(map(int, input_str.split()))
    return a, b, c


if __name__ == "__main__":
    input_str = input()
    a, b, c = read_input(input_str)
    a, b, c = sort_3_numbers(a, b, c)
    print(b)
