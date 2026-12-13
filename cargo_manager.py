"""HASH TABLE CLASS"""

from cargo_supply import CargoSupply, gen_serial_num

class CargoManager:
    def __init__(self):
        self.cargo_manifest = {} #Dictionary/Hash Table

    def add_cargo(self, cargo: CargoSupply): # Adds Cargo Object to Dictionary/Hash Table
        while cargo.serial_num in self.cargo_manifest:
            cargo.serial_num = gen_serial_num() # Regenerates serial number while it is spotted in the list.
        self.cargo_manifest[cargo.serial_num] = cargo

    def get_cargo(self, serial_num): # Shows Cargo based on Serial Number
        return self.cargo_manifest.get(serial_num)

    def remove_cargo(self, serial_num): # Removes Cargo Object based on Serial Number
        if serial_num in self.cargo_manifest:
            del self.cargo_manifest[serial_num]
            return True
        return False

    def inventory(self):
        return list(self.cargo_manifest.values())

    def __len__(self):
        return len(self.cargo_manifest)

    def __repr__(self):
        return f"CargoManager(total_cargo={len(self.cargo_manifest)})"

    