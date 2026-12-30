#!/usr/bin/env python3

import random
import string
import sys


def fail(message: str) -> None:
    print(f"Ошибка: {message}", file=sys.stderr)
    sys.exit(1)


def parse_int(value: str, name: str) -> int:
    try:
        return int(value)
    except ValueError:
        fail(f"{name} должно быть целым числом")


def main() -> None:
    args = sys.argv[1:]

    if not args:
        fail("не указана команда")

    command = args[0]

    if command == "number":
        if len(args) != 3:
            fail("использование: random_gen.py number <min> <max>")

        min_value = parse_int(args[1], "min")
        max_value = parse_int(args[2], "max")

        if min_value > max_value:
            fail("min не может быть больше max")

        print(random.randint(min_value, max_value))

    elif command == "string":
        if len(args) != 2:
            fail("использование: random_gen.py string <length>")

        length = parse_int(args[1], "длина")

        if length < 0:
            fail("длина не может быть отрицательной")

        alphabet = string.ascii_letters + string.digits
        print("".join(random.choice(alphabet) for _ in range(length)))

    else:
        fail(f"неизвестная команда: {command}")

    sys.exit(0)


if __name__ == "__main__":
    main()
