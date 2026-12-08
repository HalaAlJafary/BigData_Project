#!/usr/bin/env python3
import sys
import math

# Task 3.2: allowed values, and the words that mean "missing"
TX_TYPES = {"PAYMENT", "TRANSFER", "WITHDRAWAL", "POS_PURCHASE", "ONLINE_CARD"}
CHANNELS = {"MOBILE", "WEB", "ATM", "BRANCH"}
MISSING = {"", "NA", "NULL"}

# Read the raw file line by line
for line in sys.stdin:
    # Split into columns and trim spaces (Task 3.1)
    fields = [f.strip() for f in line.strip().split(",")]

    # Task 2.1: drop rows that do not have 10 fields
    if len(fields) != 10:
        continue

    # Give each column a name
    (tx_id, timestamp, hour_step, account_id, merchant_id,
     tx_type, channel, amount, age, flagged) = fields

    # Task 2.1: drop the header row
    if tx_id.lower() == "tx_id":
        continue

    # Task 2.1: drop rows with empty / NA / NULL in required fields
    if any(v.upper() in MISSING for v in (tx_id, timestamp, account_id, merchant_id)):
        continue

    # Tasks 2.2 and 2.3: convert to numbers, drop the row if it fails
    try:
        amount_value = float(amount)
        hour_value = int(hour_step)
        age_value = int(age)
    except ValueError:
        continue

    # Task 2.2: amount must be greater than 0
    if not math.isfinite(amount_value) or amount_value <= 0:
        continue
    # Task 2.3: hour_step must be from 0 to 719
    if hour_value < 0 or hour_value > 719:
        continue
    # Task 2.3: account_age_days must be 0 or more
    if age_value < 0:
        continue

    # Task 2.4: is_flagged must be 0 or 1
    if flagged not in ("0", "1"):
        continue

    # Task 3.1: convert to UPPERCASE
    tx_type = tx_type.upper()
    channel = channel.upper()
    # Task 3.2: keep only allowed values
    if tx_type not in TX_TYPES or channel not in CHANNELS:
        continue

    # Task 4: rebuild the 10 columns in the required order
    row = ",".join([tx_id, timestamp, hour_step, account_id, merchant_id,
                    tx_type, channel, amount, age, flagged])

    # Task 1: key = tx_id so the reducer can remove duplicates
    print(tx_id + "\t" + row)
