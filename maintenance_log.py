"""MAINTENANCE LOG CLASS"""

class MaintenanceLog:
    def __init__(self, component_name, priority_level, description):
        self.component_name = component_name
        self.priority_level = priority_level
        self.description = description

    def __lt__(self, other):
        if not isinstance(other, MaintenanceLog):
            return NotImplemented
        return self.priority_level < other.priority_level

    def __repr__(self):
        return f"MaintenanceLog(component_name='{self.component_name}', priority_level={self.priority_level}, description='{self.description}')"

    def __str__(self):
        return f"[P{self.priority_level}] {self.component_name}: {self.description}"

def priority_sorting(array): # Insertion Sort used to sort by priority.
    for i in range(1, len(array)):
        key = array[i]
        j = i - 1
        while j >= 0 and key < array[j]:
            array[j + 1] = array[j]
            j -= 1
        array[j + 1] = key
    return array