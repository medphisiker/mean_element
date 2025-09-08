def compare_and_swap(a: int, b: int):
    """
    Сравнивает два числа и меняет их местами, если первое больше второго.
    
    Временная сложность O(1).
    Пространственная сложность O(1).

    Parameters
    ----------
    a : int
        Первое число для сравнения.
    b : int
        Второе число для сравнения.

    Returns
    -------
    tuple
        Кортеж (a, b), где a <= b.
    """
    if a > b:
        a, b = b, a

    return a, b


def sort_3_numbers(a: int, b: int, c: int):
    """
    Сортирует три числа в порядке возрастания с использованием сравнения и обмена.

    Временная сложность O(1).
    Пространственная сложность O(1).
    
    Parameters
    ----------
    a : int
        Первое число.
    b : int
        Второе число.
    c : int
        Третье число.

    Returns
    -------
    tuple
        Кортеж (a, b, c) в порядке возрастания.
    """
    a, b = compare_and_swap(a, b)
    b, c = compare_and_swap(b, c)
    a, b = compare_and_swap(a, b)

    return a, b, c


def read_input(input_str):
    """
    Читает входную строку и разбирает три целых числа.
    
    Временная сложность O(1).
    Пространственная сложность O(1).
    
    Поскольку на вход всегда подается строка с 3мя числами.

    Parameters
    ----------
    input_str : str
        Строка, содержащая три целых числа, разделенных пробелами.

    Returns
    -------
    tuple
        Кортеж из трех целых чисел (a, b, c).
    """
    a, b, c = list(map(int, input_str.split()))
    return a, b, c


if __name__ == "__main__":
    input_str = input()
    a, b, c = read_input(input_str)
    a, b, c = sort_3_numbers(a, b, c)
    print(b)
