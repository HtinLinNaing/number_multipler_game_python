# -*- coding: utf-8 -*-
"""
Created on Mon May  4 12:36:47 2026

@author: Htin Lin Naing
"""
def get_multiplier():
    while True:
        try:
            return int(input("Enter the multiplier: "))
        except ValueError:
            print("Please enter a whole number.")

def check_inputs(numbers):
    """Asks for just one number and adds it to the list."""
    while True:
        try:
            val = int(input(f"Enter number #{len(numbers) + 1}: "))
            numbers.append(val)
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    return numbers

def stop_continue(check_in_nums):
    # If we haven't even hit 5 yet, don't ask to stop, just keep going
    if len(check_in_nums) < 5:
        return False
        
    inputs_stop = input("Type 'stop' to finish or press Enter to add more: ").lower().strip()    
    if inputs_stop == "stop":
        return True
    return False
        
def check_victory(numbers, multi):
    print("\n--- FINAL RESULT ---")
    if is_victory(numbers, multi):
        print(f"Congratulation - with {len(numbers)} numbers, it is a Victory")
    else:
        print(f"Sorry - with {len(numbers)} numbers, it is a Defeat")
        
def is_victory(numbers, multi):
    """The 'Engine': Only handles the logic. Returns True or False."""
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            if i != j:
                if numbers[i] == numbers[j] * multi:
                    return True
    else:
        return False

            
def report_progress(numbers, multi):
    score = calculate_score(numbers, multi) # Use the score here
    if score > 0:
        print(f">>> Current Status: VICTORY detected! (Current Score: {score})")
    else:
        print(">>> Current Status: Still looking...")


def calculate_score(numbers, multi):
    score = 0
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            if i != j:
                if numbers[i] == numbers[j] * multi:
                    score += 1
    return score




inputs_multipliers = get_multiplier()
input_numbers = []

while True:
    input_numbers = check_inputs(input_numbers)
    report_progress(input_numbers, inputs_multipliers)
    if stop_continue(input_numbers):
        break

check_victory(input_numbers, inputs_multipliers)
