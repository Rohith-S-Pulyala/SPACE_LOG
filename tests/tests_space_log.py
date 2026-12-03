"""UNIT TESTING"""

import unittest

from cargo_supply import CargoSupply
#from maintenance_log import MaintenanceLog, priority_sorting
from cargo_manager import CargoManager

class TestSpaceLog(unittest.TestCase):

    def setUp(self):
        """Runs before every test"""
        self.manager = CargoManager() # Hash Table Declared and Initialized
        self.cargo = CargoSupply("Food/Nutrition", 45.0, "11/26/2026") # Cargo Supply Object Initialized

    def test_add_cargo_and_get_cargo(self):
        self.manager.add_cargo(self.cargo) # Adds cargo to hash table
        self.assertEqual(len(self.manager), 1)

        found = self.manager.get_cargo(self.cargo.serial_num) # Confirms cargo is logged in hash table
        self.assertEqual(found.category, "Food/Nutrition")

    def test_get_nonexistent_cargo_from_table(self):
        result = self.manager.get_cargo("SE-FAKE-ID12") # Non-Existent Serial Number
        self.assertIsNone(result)

    def test_remove_cargo(self):
        self.manager.add_cargo(self.cargo)
        success = self.manager.remove_cargo(self.cargo.serial_num) # Removes cargo by searching for serial number.

        self.assertTrue(success) # Removal Confirmation
        self.assertEqual(len(self.manager), 0)

        self.assertFalse(self.manager.remove_cargo("INVALID-SERIAL")) # Proves whether removal was or was not a success

if __name__ == "__main__":
    unittest.main()