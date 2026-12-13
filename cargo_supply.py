"""CARGO SUPPLY CLASS"""

import secrets
import string

class CargoSupply:
    def __init__(self, category, weight, expiration_date, prefix="SE"):
        self.serial_num = gen_serial_num(prefix)
        self.category = category
        self.weight = weight
        self.expiration_date = expiration_date

    def __str__(self): # String Function to display Cargo Details
        return (
            f"[Serial #: {self.serial_num}] [Category: {self.category}] "
            f"[Weight: {self.weight}] [Expiration Date: {self.expiration_date}]"
        )

@staticmethod
def gen_serial_num(prefix="SE"): #Serial Number Generator
    jumble = string.ascii_uppercase + string.digits

    block1 ="".join(secrets.choice(jumble) for _ in range(4))
    block2 ="".join(secrets.choice(jumble) for _ in range(4))

    return f"{prefix}-{block1}-{block2}"

    
