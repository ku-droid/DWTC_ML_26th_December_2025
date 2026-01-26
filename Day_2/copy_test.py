import copy

original_list = [[1, 2], [3, 4]]

# Shallow copy
shallow_copied_list = copy.copy(original_list) 
# Deep copy
deep_copied_list = copy.deepcopy(original_list)

# Modify a nested element in the shallow copy
shallow_copied_list[0][0] = 99

print(f"Original after shallow modification: {original_list}") 
# Output: Original after shallow modification: [[99, 2], [3, 4]] - Original IS affected!

# Modify a nested element in the deep copy
deep_copied_list[0][0] = 100

print(f"Original after deep modification:   {original_list}")
# Output: Original after deep modification:   [[99, 2], [3, 4]] - Original is NOT affected!

a =10

def change():
    x =200
