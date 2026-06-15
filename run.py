# ---------- Stage 1: Log a single expense ----------
# Lesson: Every program starts tiny. Grab a description (a string) and an
#         amount (a number), then print them back nicely. Remember: input()
#         ALWAYS hands you a string, so convert the amount with float().
# Task:   Ask for a description and an amount, store each in a variable, then
#         print a tidy line like:  Logged: Coffee for £3.50
#         Use an f-string, and format the amount to 2 decimals with {amount:.2f}.
# 💾 COMMIT:  "Stage 1: log a single expense"
description = input("Name the purchase item: \n")
amount = float(input("How much did it cost? \n"))

print(f"Logged: {description}: £{amount:.2f}")
