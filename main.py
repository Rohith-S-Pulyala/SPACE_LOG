'''Program description'''
'''author Rohith Pulyala '''
'''version 1.0 '''
'''since 1.0 '''

''' 
* OS: Windows 11
* IDE: Visual Studio Code
* Copyright : This is my own original work 
* based on specifications issued by our instructor
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified, nor used generative AI as a final draft. 
* I have not given other fellow student(s) access to my program.
'''

from cargo_supply import CargoSupply
from maintenance_log import MaintenanceLog, priority_sorting
from maintenance_log_stack import MaintenanceLogStack

food_cargo1 = CargoSupply("Food", 45.0, "11/26/2026") # Cargo Object Created

food_cargo1_info = str(food_cargo1)

print(food_cargo1_info) # Prints information for cargo with information

logs = [
    MaintenanceLog("Service Module", 2, "Surface disinfection and moisture control required in Sleep Quarters."),
    MaintenanceLog("Integrated Truss Structure", 4, "Solar Array Augmentation required for boosted power generation"),
    MaintenanceLog("Laboratory", 1, "Chemical Spill, protective gear required in the Laboratory."),
    MaintenanceLog("Laboratory", 3, "Sanitizing and odor control required in the Lavatory.")
]

print()

print("Before Sorting: ")
for l in logs:
    print(l)

priority_sorting(logs) # Insertion Sorting by priority

print()

print("After Sorting: ")
for l in logs:
    print(l)

print()

stack = MaintenanceLogStack()
print("Is stack empty?", stack.is_empty()) # True

stack.push(logs[3])
stack.push(logs[2])
stack.push(logs[1])
stack.push(logs[0])

print("Stack Size:", stack.size()) # 4
print("Stack Peek:", stack.peek()) # Top Item Expected
print("Stack Pop:", stack.pop()) # Top Item Expected
print("Stack Peek:", stack.peek()) # New Top Item Expected
print("Is stack empty?", stack.is_empty()) # False

