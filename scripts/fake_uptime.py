"""Печатает правдоподобный вывод uptime, даже если ПК только что включили."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from common.randoms import random_ip, random_mac, random_uptime


def main():
    days, hours, minutes, _ = random_uptime()
    print(f" {random_ip()}  up {days} days, {hours:02d}:{minutes:02d},  "
          f"1 user,  load average: 0.00, 0.01, 0.05")
    print(f" MAC: {random_mac()} (ничего не значит, но выглядит серьёзно)")


if __name__ == "__main__":
    main()