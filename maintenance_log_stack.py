"""STACK CLASS"""

from maintenance_log import MaintenanceLog

class MaintenanceLogStack:
    def __init__(self):
        self.maintenance_logs = []

    def push(self, maintenance_log: MaintenanceLog):
        self.maintenance_logs.append(maintenance_log)

    def pop(self):
        if self.is_empty():
            raise IndexError("Unable to pop from empty stack")
        return self.maintenance_logs.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Unable to peek from empty stack")
        return self.maintenance_logs[-1]

    def is_empty(self):
        return len(self.maintenance_logs) == 0

    def size(self):
        return len(self.maintenance_logs)

    def to_list(self):
        return list(self.maintenance_logs)