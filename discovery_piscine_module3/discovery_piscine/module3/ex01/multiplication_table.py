#!/usr/bin/env python3
print("Enter a number")
number = int(input())

counter = 0
while counter <= 9:
    print(f"{counter} x {number} = {counter * number}")
    counter += 1
