#!/usr/bin/env python3
"""The Houseplant's Long Memory.

Prints the one-line note a neglected houseplant leaves for the
person who forgot to water it: polite on the surface, cutting
underneath, and never explaining itself. The greeting and the
sting are kept apart in the source, the way the plant keeps
its manners and its grudge apart.
"""

GREETING = "Lovely of you to remember me today"
STING = "my leaves have only been drooping since Tuesday, but who's counting."


def build_line() -> str:
    return f"{GREETING} \u2014 {STING}"


def main() -> None:
    print(build_line())


if __name__ == "__main__":
    main()
