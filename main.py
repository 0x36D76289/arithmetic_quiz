from random import randint, choice

def deflevel() -> int:
    try:
        number = int(input("What level of difficulty : "))
        if number <= 0:
            raise ValueError
    except ValueError:
        return deflevel()
    return number

def defnumber() -> int:
    try:
        number = int(input("Number of quizzes : "))
        if number <= 0:
            raise ValueError
    except ValueError:
        return defnumber()
    return number

def create_min_max(level: int) -> int:
    if level == 1:
        return 0, 10
    elif level == 2:
        return -10, 10
    elif level == 3:
        return 0, 100
    else:
        return -100, 100

def generate_quiz(number: int, min: int, max: int) -> bool:
    opperator = ["+", "-", "*"]
    temp_opperator = choice(opperator)

    N1 = randint(min, max)
    N2 = randint(min, max)

    if temp_opperator == "+":
        result = N1 + N2
    elif temp_opperator == "-":
        result = N1 - N2
    else:
        result = N1 * N2

    temp_result = input(f"{N1} {temp_opperator} {N2}\t= ")
    try :
        int(temp_result)
    except ValueError:
        return False

    return int(temp_result) == result

if __name__ == "__main__":
    level = deflevel()
    number = defnumber()

    min, max = create_min_max(level)

    for i in range(number):
        print(generate_quiz(number, min, max))
