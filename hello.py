"""引数で受け取った名前に挨拶を返すスクリプト。"""

import sys


def greet(name: str) -> str:
    """名前を受け取って挨拶文を返す。"""
    return f"Hello, {name}!"


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python hello.py <name>")
        sys.exit(1)

    name = sys.argv[1]
    print(greet(name))


if __name__ == "__main__":
    main()