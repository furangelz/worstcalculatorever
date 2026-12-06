import random

OPERATIONS = {
    1: "Addition",
    2: "Subtraction",
    3: "Multiplication",
    4: "Division",
    5: "Modulo",
    6: "Exponentiation"
}


def write(f, line="", indent=0):
    f.write("    " * indent + line + "\n")


def generate_number(f, variable, label, indent=0):
    numbers = list(range(100000))
    numbers.remove(1)
    random.shuffle(numbers)
    numbers.insert(0, 1)

    for number in numbers:
        write(f, f"if {variable} == -1:", indent)
        write(f, f"_value = {number}", indent + 1)
        write(f, f"_check = _value == {number}", indent + 1)
        write(f, "if _check:", indent + 1)
        write(f, "_temporary = _value + 0", indent + 2)
        write(f, "_temporary = _temporary * 1", indent + 2)
        write(f, "_temporary = _temporary - 0", indent + 2)
        write(f, f"if bool(_temporary == {number}):", indent + 2)
        write(f, "try:", indent + 3)
        write(f, "_result = int(str(_temporary))", indent + 4)
        write(f, "except ValueError:", indent + 3)
        write(f, "_result = -1", indent + 4)
        write(f, f"if _result == {number}:", indent + 3)
        write(
            f,
            f'if input("Is {label} number is {number}? (Yes/No): ") == "Yes":',
            indent + 4
        )
        write(
            f,
            'if input("Are you sure? (Yes/No): ") == "Yes":',
            indent + 5
        )
        write(f, f"{variable} = {number}", indent + 6)
        write(f, "_confirmed = True", indent + 6)
        write(f, "_confirmed = bool(_confirmed)", indent + 6)
        write(f, "if _confirmed:", indent + 6)
        write(f, "pass", indent + 7)
        write(f)


def generate_operations(f, left, right, result, index):
    choices = list(OPERATIONS.items())
    random.shuffle(choices)

    write(
        f,
        f'print("What do you want to do with {left} and {right} number?")'
    )
    write(f, f"op{index} = -1")

    for number, name in choices:
        write(f, f"if op{index} == -1:")
        write(f, f"_value = {number}", 1)
        write(f, f"_check = _value == {number}", 1)
        write(f, "if _check:", 1)
        write(f, "_temporary = _value + 0", 2)
        write(f, "_temporary = _temporary * 1", 2)
        write(f, f"if _temporary == {number}:", 2)
        write(
            f,
            f'if input("Is operation {name}? (Yes/No): ") == "Yes":',
            3
        )
        write(
            f,
            'if input("Are you sure? (Yes/No): ") == "Yes":',
            4
        )
        write(f, f"op{index} = {number}", 5)
        write(f)

    write(f, f"if op{index} == 1:")
    write(f, f"{result} = {left} + {right}", 1)
    write(f, f"elif op{index} == 2:")
    write(f, f"{result} = {left} - {right}", 1)
    write(f, f"elif op{index} == 3:")
    write(f, f"{result} = {left} * {right}", 1)
    write(f, f"elif op{index} == 4:")
    write(f, f"if {right} == 0:", 1)
    write(f, 'raise ZeroDivisionError("Cannot divide by zero")', 2)
    write(f, f"{result} = {left} / {right}", 1)
    write(f, f"elif op{index} == 5:")
    write(f, f"if {right} == 0:", 1)
    write(f, 'raise ZeroDivisionError("Cannot modulo by zero")', 2)
    write(f, f"{result} = {left} % {right}", 1)
    write(f, f"elif op{index} == 6:")
    write(f, f"{result} = {left} ** {right}", 1)
    write(f)


with open("main.py", "w") as f:

    write(f, "a = -1")
    write(f, "b = -1")
    write(f, "c = -1")
    write(f, "d = -1")
    write(f, "e = -1")
    write(f)

    write(f, "_use_d = False")
    write(f, "_use_e = False")
    write(f)

    write(f, 'if input("Wanna add 3rd number? (Yes/No): ") == "Yes":')
    write(f, 'if input("Are you sure? (Yes/No): ") == "Yes":', 1)
    write(f, "_use_d = True", 2)
    write(f)

    write(f, 'if input("Wanna add 4th number? (Yes/No): ") == "Yes":')
    write(f, 'if input("Are you sure? (Yes/No): ") == "Yes":', 1)
    write(f, "_use_e = True", 2)
    write(f)

    generate_number(f, "a", "first")
    generate_number(f, "b", "second")

    write(f, "if _use_d:")
    generate_number(f, "d", "third", 1)

    write(f, "if _use_e:")
    generate_number(f, "e", "fourth", 1)

    generate_operations(f, "a", "b", "r1", 1)

    write(f, "_answer = r1")

    write(f, "if _use_d:")
    generate_operations(f, "_answer", "d", "r2", 2)
    write(f, "_answer = r2", 1)

    write(f, "if _use_e:")
    generate_operations(f, "_answer", "e", "r3", 3)
    write(f, "_answer = r3", 1)

    write(f, 'print("Result:", _answer)')

print("Generated main.py")
