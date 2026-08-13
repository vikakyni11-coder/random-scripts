"""Печатает случайное ascii-лицо. Всё."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from common.randoms import random_face


def main():
    print(random_face())


if __name__ == "__main__":
    main()