"""HASH TABLE CLASS"""

from cargo_supply import CargoSupply

class CargoManager:
    def __init__(self):
        self.cargo_manifest = {} #Dictionary/Hash Table

    def add_cargo(self, cargo: CargoSupply):
        #TODO: Hash Table Add Method needs args and add code.
        self.cargo_manifest[cargo.serial_num] = cargo

    def get_cargo(self, serial_num):
        #TODO: Hash Table get Method needs args and accessor code.
        return self.cargo_manifest.get(serial_num)

    def remove_cargo(self, serial_num):
        #TODO: Hash Table Add Method needs args and remove code.
        if serial_num in self.cargo_manifest:
            del self.cargo_manifest[serial_num]
            return True
        return False

    def __len__(self):
        return len(self.cargo_manifest)

    def __repr__(self):
        return f"CargoManager(total_cargo={len(self.cargo_manifest)})"

    