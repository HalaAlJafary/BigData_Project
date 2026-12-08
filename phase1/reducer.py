#!/usr/bin/env python3
import sys

previous_id = None

for line in sys.stdin:
    tx_id, row = line.rstrip("\n").split("\t", 1)

    # Input is sorted by tx_id, so duplicates are next to each other
    if tx_id != previous_id:
        print(row)
        previous_id = tx_id
