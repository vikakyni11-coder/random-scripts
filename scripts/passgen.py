"""Простой генератор паролей."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from common.randoms import random_hex, random_string


def main():
    print("password:", random_string(16))
    print("hex     :", random_hex(32))


if __name__ == "__main__":
    main()