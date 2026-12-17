#!/usr/bin/env python3
table = 0
while table <= 10:
    print(f"Table of {table}:", end="")
    counter = 0
    while counter <= 10:
        print(f" {table * counter}", end="")
        counter += 1
    print()
    table += 1
