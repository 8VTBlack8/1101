def factorial(n):
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def factorial_list(num):
    result_list = []
    for i in range(num, 0, -1):
        result_list.append(factorial(i))
    return result_list


if __name__ == "__main__":
    number = int(input("Введите натуральное целое число: "))

    fact = factorial(number)
    print(f"Факториал числа {number} это: {fact}")

    fact_list = factorial_list(fact)

print(f"Список факториалов от {fact} до 1: {fact_list}")