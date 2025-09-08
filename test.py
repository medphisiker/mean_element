from main import read_input, sort_3_numbers

def test():
    """
    Запускает серию тестов для функции sort_3_numbers.

    Временная сложность O(1).
    Пространственная сложность O(1).

    Поскольку количество тестов фиксировано.

    Parameters
    ----------
    Нет параметров.

    Returns
    -------
    None
    """
    # Пример 1 Числа уже упорядочены
    input_str = "1 2 3"
    right_answer = 2
    
    make_test(input_str, right_answer)
    
    # Пример 2 Числа не упорядочены и есть отрицательные
    input_str = "1000 -1000 0"
    right_answer = 0
    
    make_test(input_str, right_answer)
    
    # Пример 3 Два одинаковых числа
    input_str = "3 1 3"
    right_answer = 3
    
    make_test(input_str, right_answer)
    
    # Тест Три одинаковых числа
    input_str = "2 2 2"
    right_answer = 2
    
    make_test(input_str, right_answer)

def make_test(input_str, right_answer):
    """
    Выполняет тест для заданной входной строки и правильного ответа.

    Parameters
    ----------
    input_str : str
        Строка с тремя числами, разделенными пробелами.
    right_answer : int
        Ожидаемый средний элемент после сортировки.

    Returns
    -------
    None
        Выводит результаты и проверяет утверждение.
    """
    print()
    print(input_str)
    print(right_answer)
    a,b,c = read_input(input_str)
    a,b,c = sort_3_numbers(a,b,c)
    print(a,b,c)
    assert b == right_answer

if __name__ == "__main__":
    test()